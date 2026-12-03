import pytest
from contextlib import closing
from database import conectar
from auth import gerar_hash
from fidelidade import (
    registrar_compra,
    consultar_saldo,
    consultar_historico,
    resgatar_recompensa,
    cancelar_compra
)


@pytest.fixture
def dados_teste(banco_teste):
    with closing(conectar(banco_teste)) as conexao:
        conexao.executemany("""
            INSERT INTO usuarios
            (id_usuario, nome, email, senha_hash, tipo_usuario)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (1, "Cliente", "cliente@teste.com",
             gerar_hash("SenhaCliente123"), "cliente"),
            (2, "Atendente", "atendente@teste.com",
             gerar_hash("SenhaAtendente123"), "atendente")
        ])

        conexao.executemany("""
            INSERT INTO unidades
            (id_unidade, nome, cidade)
            VALUES (?, ?, ?)
        """, [
            (1, "Unidade Recife", "Recife"),
            (2, "Unidade Tatuí", "Tatuí")
        ])

        conexao.execute("""
            INSERT INTO recompensas
            (id_recompensa, nome_produto, pontos_necessarios)
            VALUES (1, 'Tapioca', 60)
        """)

        conexao.commit()

    return banco_teste


def test_compra_aprovada(dados_teste):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    assert sucesso is True
    assert consultar_saldo(1, 1, dados_teste) == 100


def test_compra_recusada(dados_teste):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, False, dados_teste
    )

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_teste) == 0


def test_compra_duplicada(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_teste) == 100


def test_resgate_recompensa(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    sucesso, _ = resgatar_recompensa(
        1, 1, 1, 1, dados_teste
    )

    assert sucesso is True
    assert consultar_saldo(1, 1, dados_teste) == 40


def test_resgate_saldo_insuficiente(dados_teste):
    sucesso, mensagem = resgatar_recompensa(
        1, 1, 1, 1, dados_teste
    )

    assert sucesso is False
    assert mensagem == "Saldo insuficiente."
    assert consultar_saldo(1, 1, dados_teste) == 0


def test_resgate_outra_unidade(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    sucesso, _ = resgatar_recompensa(
        1, 2, 1, 1, dados_teste
    )

    assert sucesso is True
    assert consultar_saldo(1, 1, dados_teste) == 40


def test_cancelamento_compra(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    sucesso, _ = cancelar_compra(1, 2, dados_teste)

    assert sucesso is True
    assert consultar_saldo(1, 1, dados_teste) == 0


def test_cancelamento_duplicado(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    cancelar_compra(1, 2, dados_teste)

    sucesso, _ = cancelar_compra(1, 2, dados_teste)

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_teste) == 0


def test_estorno_saldo_negativo(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    resgatar_recompensa(1, 1, 1, 1, dados_teste)

    cancelar_compra(1, 2, dados_teste)

    assert consultar_saldo(1, 1, dados_teste) == -60


def test_historico_movimentacoes(dados_teste):
    registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    resgatar_recompensa(1, 1, 1, 1, dados_teste)

    cancelar_compra(1, 2, dados_teste)

    historico = consultar_historico(1, 1, dados_teste)

    assert len(historico) == 3

    assert [
        m["tipo_movimentacao"] for m in historico
    ] == ["estorno", "resgate", "credito"]

    assert [
        m["quantidade_pontos"] for m in historico
    ] == [-100, -60, 100]