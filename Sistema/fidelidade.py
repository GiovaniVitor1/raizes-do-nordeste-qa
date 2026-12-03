from contextlib import closing
from database import conectar, DB_PATH
from pagamento import processar_pagamento


def calcular_pontos(valor):
    if type(valor) is not int or valor <= 0:
        raise ValueError("Valor da compra inválido.")

    return valor // 100


def registrar_compra(id_compra, id_cliente, id_unidade,
                     valor, id_operador, aprovado=True,
                     caminho=DB_PATH):

    if type(id_compra) is not int or id_compra <= 0:
        return False, "Código da compra inválido."

    if type(valor) is not int or valor <= 0:
        return False, "Valor da compra inválido."

    with closing(conectar(caminho)) as conexao:
        conexao.execute("BEGIN IMMEDIATE")

        operador = conexao.execute("""
            SELECT tipo_usuario FROM usuarios
            WHERE id_usuario = ?
        """, (id_operador,)).fetchone()

        if not operador or operador["tipo_usuario"] not in (
            "atendente", "administrador"
        ):
            return False, "Permissão negada."

        cliente = conexao.execute("""
            SELECT id_usuario FROM usuarios
            WHERE id_usuario = ?
            AND tipo_usuario = 'cliente'
        """, (id_cliente,)).fetchone()

        if not cliente:
            return False, "Cliente não encontrado."

        unidade = conexao.execute("""
            SELECT id_unidade FROM unidades
            WHERE id_unidade = ?
        """, (id_unidade,)).fetchone()

        if not unidade:
            return False, "Unidade não encontrada."

        compra = conexao.execute("""
            SELECT id_compra FROM compras
            WHERE id_compra = ?
        """, (id_compra,)).fetchone()

        if compra:
            return False, "Compra já registrada."

        pagamento = processar_pagamento(valor, aprovado)

        status_compra = (
            "concluida"
            if pagamento["status"] == "aprovado"
            else "recusada"
        )

        conexao.execute("""
            INSERT INTO compras
            (id_compra, id_cliente, id_unidade, valor,
             status_pagamento, status_compra)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (id_compra, id_cliente, id_unidade, valor,
              pagamento["status"], status_compra))

        if pagamento["status"] == "recusado":
            conexao.commit()
            return False, "Pagamento recusado."

        pontos = calcular_pontos(valor)

        conexao.execute("""
            INSERT INTO movimentacoes
            (id_cliente, id_unidade, id_compra,
             tipo_movimentacao, quantidade_pontos)
            VALUES (?, ?, ?, 'credito', ?)
        """, (id_cliente, id_unidade, id_compra, pontos))

        conexao.commit()

        return True, f"Compra concluída! {pontos} pontos creditados."

def validar_acesso(conexao, id_cliente, id_operador):
    operador = conexao.execute("""
        SELECT tipo_usuario FROM usuarios
        WHERE id_usuario = ?
    """, (id_operador,)).fetchone()

    if not operador:
        raise PermissionError("Acesso não autorizado.")

    if operador["tipo_usuario"] == "cliente":
        if id_cliente != id_operador:
            raise PermissionError("Permissão negada.")

    cliente = conexao.execute("""
        SELECT id_usuario FROM usuarios
        WHERE id_usuario = ?
        AND tipo_usuario = 'cliente'
    """, (id_cliente,)).fetchone()

    if not cliente:
        raise ValueError("Cliente não encontrado.")


def consultar_saldo(id_cliente, id_operador, caminho=DB_PATH):
    with closing(conectar(caminho)) as conexao:
        validar_acesso(conexao, id_cliente, id_operador)

        resultado = conexao.execute("""
            SELECT COALESCE(SUM(quantidade_pontos), 0) AS saldo
            FROM movimentacoes
            WHERE id_cliente = ?
        """, (id_cliente,)).fetchone()

        return resultado["saldo"]


def consultar_historico(id_cliente, id_operador, caminho=DB_PATH):
    with closing(conectar(caminho)) as conexao:
        validar_acesso(conexao, id_cliente, id_operador)

        movimentacoes = conexao.execute("""
            SELECT
                m.id_movimentacao,
                u.nome AS unidade,
                m.tipo_movimentacao,
                m.quantidade_pontos,
                m.data_movimentacao
            FROM movimentacoes m
            JOIN unidades u
                ON m.id_unidade = u.id_unidade
            WHERE m.id_cliente = ?
            ORDER BY m.id_movimentacao DESC
        """, (id_cliente,)).fetchall()

        return [dict(m) for m in movimentacoes]

def resgatar_recompensa(id_cliente, id_unidade,
                        id_recompensa, id_operador,
                        caminho=DB_PATH):

    with closing(conectar(caminho)) as conexao:
        conexao.execute("BEGIN IMMEDIATE")

        try:
            validar_acesso(conexao, id_cliente, id_operador)
        except (PermissionError, ValueError) as erro:
            return False, str(erro)

        unidade = conexao.execute("""
            SELECT id_unidade FROM unidades
            WHERE id_unidade = ?
        """, (id_unidade,)).fetchone()

        if not unidade:
            return False, "Unidade não encontrada."

        recompensa = conexao.execute("""
            SELECT * FROM recompensas
            WHERE id_recompensa = ?
            AND disponivel = 1
        """, (id_recompensa,)).fetchone()

        if not recompensa:
            return False, "Recompensa indisponível."

        resultado = conexao.execute("""
            SELECT COALESCE(SUM(quantidade_pontos), 0) AS saldo
            FROM movimentacoes
            WHERE id_cliente = ?
        """, (id_cliente,)).fetchone()

        saldo = resultado["saldo"]
        pontos = recompensa["pontos_necessarios"]

        if saldo < pontos:
            return False, "Saldo insuficiente."

        conexao.execute("""
            INSERT INTO movimentacoes
            (id_cliente, id_unidade, id_recompensa,
             tipo_movimentacao, quantidade_pontos)
            VALUES (?, ?, ?, 'resgate', ?)
        """, (id_cliente, id_unidade, id_recompensa, -pontos))

        conexao.commit()

        return True, "Recompensa resgatada com sucesso!"    

def cancelar_compra(id_compra, id_operador, caminho=DB_PATH):
    with closing(conectar(caminho)) as conexao:
        conexao.execute("BEGIN IMMEDIATE")

        operador = conexao.execute("""
            SELECT tipo_usuario FROM usuarios
            WHERE id_usuario = ?
        """, (id_operador,)).fetchone()

        if not operador or operador["tipo_usuario"] not in (
            "atendente", "administrador"
        ):
            return False, "Permissão negada."

        compra = conexao.execute("""
            SELECT * FROM compras
            WHERE id_compra = ?
        """, (id_compra,)).fetchone()

        if not compra:
            return False, "Compra não encontrada."

        if compra["status_compra"] == "cancelada":
            return False, "Compra já cancelada."

        if compra["status_compra"] != "concluida":
            return False, "Compra não pode ser cancelada."

        credito = conexao.execute("""
            SELECT quantidade_pontos FROM movimentacoes
            WHERE id_compra = ?
            AND tipo_movimentacao = 'credito'
        """, (id_compra,)).fetchone()

        if not credito:
            return False, "Crédito de pontos não encontrado."

        pontos = credito["quantidade_pontos"]

        conexao.execute("""
            UPDATE compras
            SET status_compra = 'cancelada'
            WHERE id_compra = ?
        """, (id_compra,))

        conexao.execute("""
            INSERT INTO movimentacoes
            (id_cliente, id_unidade, id_compra,
             tipo_movimentacao, quantidade_pontos)
            VALUES (?, ?, ?, 'estorno', ?)
        """, (compra["id_cliente"],
              compra["id_unidade"], id_compra, -pontos))

        conexao.commit()

        return True, f"Compra cancelada! {pontos} pontos estornados."