import streamlit as st
from contextlib import closing
from fidelidade import registrar_compra, cancelar_compra

from database import criar_tabelas, conectar
from auth import cadastrar_usuario, autenticar_usuario
from fidelidade import (
    consultar_saldo,
    consultar_historico,
    resgatar_recompensa
)

st.set_page_config(
    page_title="Raízes do Nordeste",
    page_icon="🌵",
    layout="wide"
)

criar_tabelas()

if "usuario" not in st.session_state:
    st.session_state.usuario = None


def tela_login():
    st.title("🌵 Raízes do Nordeste")
    st.subheader("Programa de Fidelidade")

    aba_login, aba_cadastro = st.tabs(
        ["Entrar", "Criar conta"]
    )

    with aba_login:
        with st.form("form_login"):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")

            if st.form_submit_button("Entrar", type="primary", use_container_width=True):
                usuario = autenticar_usuario(email, senha)

                if usuario:
                    st.session_state.usuario = usuario
                    st.rerun()
                else:
                    st.error("E-mail ou senha inválidos.")

    with aba_cadastro:
        with st.form("form_cadastro", clear_on_submit=True):
            nome = st.text_input("Nome completo")
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")

            st.caption(
                "Este sistema é um protótipo acadêmico. "
                "Utilize apenas dados fictícios. "
                "Os dados cadastrados serão utilizados "
                "para identificação e controle de pontos."
            )

            consentimento = st.checkbox(
                "Concordo com o uso dos dados para fins de teste."
            )

            if st.form_submit_button("Cadastrar", type="primary", use_container_width=True):

                if not consentimento:
                    st.warning("Confirme o consentimento para continuar.")
                    return

                sucesso, mensagem = cadastrar_usuario(
                    nome, email, senha,
                    consentimento=consentimento
                )

                if sucesso:
                    st.success(mensagem)
                else:
                    st.error(mensagem)


def painel_cliente(usuario):
    id_cliente = usuario["id_usuario"]

    saldo = consultar_saldo(id_cliente, id_cliente)

    indicador = st.empty()
    indicador.metric("Meu saldo de pontos", saldo)
    if saldo < 0:
        st.warning(
            "Seu saldo está negativo devido ao estorno "
            "de uma compra. Os pontos serão compensados "
            "nas próximas compras."
        )    
    st.caption("A cada R$ 1,00 inteiro em compras, ganhe 1 ponto.")

    aba_resgate, aba_historico = st.tabs(
        ["Resgatar recompensas", "Meu histórico"]
    )

    with aba_resgate:
        st.subheader("Recompensas disponíveis")

        with closing(conectar()) as conexao:
            unidades = [dict(u) for u in conexao.execute("""
                SELECT * FROM unidades
                ORDER BY nome
            """).fetchall()]

            recompensas = [dict(r) for r in conexao.execute("""
                SELECT * FROM recompensas
                WHERE disponivel = 1
                ORDER BY pontos_necessarios
            """).fetchall()]

        if unidades and recompensas:

            with st.form("form_resgate"):
                unidade = st.radio(
                "Selecione a unidade",
                unidades,
                format_func=lambda u: u["nome"]
            )

                recompensa = st.radio(
                "Selecione a recompensa",
                recompensas,
                format_func=lambda r: (
                    f"{r['nome_produto']} - "
                    f"{r['pontos_necessarios']} pontos"
                )
            )

                if st.form_submit_button("Resgatar", type="primary", use_container_width=True):
                    sucesso, mensagem = resgatar_recompensa(
                        id_cliente,
                        unidade["id_unidade"],
                        recompensa["id_recompensa"],
                        id_cliente
                    )

                    if sucesso:
                        st.success(mensagem)

                        saldo = consultar_saldo(
                            id_cliente, id_cliente
                        )

                        indicador.metric(
                            "Meu saldo de pontos", saldo
                        )

                    else:
                        st.error(mensagem)

        else:
            st.info("Nenhuma recompensa disponível.")

    with aba_historico:
        st.subheader("Histórico de movimentações")

        historico = consultar_historico(
            id_cliente, id_cliente
        )

        if historico:
            st.dataframe(
                historico,
                hide_index=True,
                column_config={
                    "id_movimentacao": "Código",
                    "unidade": "Unidade",
                    "tipo_movimentacao": "Movimentação",
                    "quantidade_pontos": "Pontos",
                    "data_movimentacao": "Data e horário"
                }
            )
        else:
            st.info("Você ainda não possui movimentações.")

def painel_atendente(usuario):
    st.subheader("Registrar compra")

    with closing(conectar()) as conexao:
        clientes = [dict(c) for c in conexao.execute("""
            SELECT id_usuario, nome, email
            FROM usuarios
            WHERE tipo_usuario = 'cliente'
            ORDER BY nome
        """).fetchall()]

        unidades = [dict(u) for u in conexao.execute("""
            SELECT * FROM unidades
            ORDER BY nome
        """).fetchall()]

    if not clientes or not unidades:
        st.warning("Nenhum cliente ou unidade cadastrada.")
        return

    with st.form("form_compra"):
        id_compra = st.number_input(
            "Código da compra",
            min_value=1,
            step=1
        )

        cliente = st.selectbox(
            "Selecione o cliente",
            clientes,
            format_func=lambda c: (
                f"{c['nome']} - {c['email']}"
            )
        )

        unidade = st.selectbox(
            "Selecione a unidade",
            unidades,
            format_func=lambda u: u["nome"]
        )

        valor = st.number_input(
            "Valor da compra (R$)",
            min_value=0.01,
            max_value=100000.00,
            step=0.01,
            format="%.2f"
        )

        pagamento = st.selectbox(
            "Simulação do pagamento",
            ["Aprovado", "Recusado"]
        )

        if st.form_submit_button("Registrar compra", type="primary", use_container_width=True):
            sucesso, mensagem = registrar_compra(
                int(id_compra),
                cliente["id_usuario"],
                unidade["id_unidade"],
                round(valor * 100),
                usuario["id_usuario"],
                pagamento == "Aprovado"
            )

            if sucesso:
                st.success(mensagem)
            else:
                st.error(mensagem)

def painel_cancelamento(usuario):
    st.subheader("Cancelar compra e estornar pontos")

    with closing(conectar()) as conexao:
        compras = [dict(c) for c in conexao.execute("""
            SELECT c.id_compra, u.nome AS cliente, c.valor
            FROM compras c
            JOIN usuarios u
                ON c.id_cliente = u.id_usuario
            WHERE c.status_compra = 'concluida'
            ORDER BY c.id_compra DESC
        """).fetchall()]

    if not compras:
        st.info("Nenhuma compra disponível para cancelamento.")
        return

    with st.form("form_cancelamento"):
        compra = st.selectbox(
            "Selecione a compra",
            compras,
            format_func=lambda c: (
                f"Compra {c['id_compra']} - "
                f"{c['cliente']} - "
                f"R$ {c['valor'] / 100:.2f}"
            )
        )

        confirmar = st.checkbox(
            "Confirmo o cancelamento da compra."
        )

        if st.form_submit_button("Cancelar compra", type="primary", use_container_width=True):
            if not confirmar:
                st.warning("Confirme o cancelamento.")
            else:
                sucesso, mensagem = cancelar_compra(
                    compra["id_compra"],
                    usuario["id_usuario"]
                )

                if sucesso:
                    st.success(mensagem)
                else:
                    st.error(mensagem)

def painel_administrador(usuario):
    if usuario["tipo_usuario"] != "administrador":
        st.error("Permissão negada.")
        return

    st.subheader("Visão geral do programa de fidelidade")

    with closing(conectar()) as conexao:
        clientes = conexao.execute("""
            SELECT COUNT(*) FROM usuarios
            WHERE tipo_usuario = 'cliente'
        """).fetchone()[0]

        compras = conexao.execute("""
            SELECT COUNT(*) FROM compras
            WHERE status_compra = 'concluida'
        """).fetchone()[0]

        cancelamentos = conexao.execute("""
            SELECT COUNT(*) FROM compras
            WHERE status_compra = 'cancelada'
        """).fetchone()[0]

        resgates = conexao.execute("""
            SELECT COUNT(*) FROM movimentacoes
            WHERE tipo_movimentacao = 'resgate'
        """).fetchone()[0]

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    col1.metric("Clientes cadastrados", clientes)
    col2.metric("Compras concluídas", compras)
    col3.metric("Compras canceladas", cancelamentos)
    col4.metric("Recompensas resgatadas", resgates)

def painel_principal():
    usuario = st.session_state.usuario

    st.sidebar.title("🌵 Raízes do Nordeste")
    st.sidebar.write(usuario["nome"])
    st.sidebar.write(
        f"Perfil: {usuario['tipo_usuario'].capitalize()}"
    )

    if st.sidebar.button("Sair"):
        st.session_state.usuario = None
        st.rerun()

    st.title(f"Bem-vindo(a), {usuario['nome']}!")
    st.subheader("Programa de Fidelidade")

    if usuario["tipo_usuario"] == "cliente":
        painel_cliente(usuario)

    elif usuario["tipo_usuario"] in (
        "atendente", "administrador"
    ):
        aba_compra, aba_cancelamento = st.tabs(
            ["Registrar compra", "Cancelar compra"]
        )

        with aba_compra:
            painel_atendente(usuario)

        with aba_cancelamento:
            painel_cancelamento(usuario)
        if usuario["tipo_usuario"] == "administrador":
            st.divider()
            painel_administrador(usuario)
    else:
        st.error("Perfil não autorizado.")


if st.session_state.usuario is None:
    esquerda, centro, direita = st.columns([1, 2, 1])

    with centro:
        tela_login()
else:
    painel_principal()