from contextlib import closing
from auth import cadastrar_usuario, autenticar_usuario
from database import conectar


def test_cadastro_cliente(banco_teste):
    sucesso, mensagem = cadastrar_usuario(
        "Cliente Teste",
        "cliente@teste.com",
        "SenhaTeste123",
        caminho=banco_teste,
        consentimento=True
    )

    assert sucesso is True

    with closing(conectar(banco_teste)) as conexao:
        usuario = conexao.execute("""
            SELECT * FROM usuarios WHERE email = ?
        """, ("cliente@teste.com",)).fetchone()

        assert usuario is not None
        assert usuario["tipo_usuario"] == "cliente"
        assert usuario["consentimento"] == 1
        assert usuario["data_consentimento"] is not None


def test_cadastro_duplicado(banco_teste):
    dados = ("Cliente Teste", "cliente@teste.com", "SenhaTeste123")

    cadastrar_usuario(
        *dados, caminho=banco_teste, consentimento=True
    )

    sucesso, mensagem = cadastrar_usuario(
        *dados, caminho=banco_teste, consentimento=True
    )

    assert sucesso is False
    assert mensagem == "E-mail já cadastrado."


def test_login_valido(banco_teste):
    cadastrar_usuario(
        "Cliente Teste", "cliente@teste.com", "SenhaTeste123",
        caminho=banco_teste, consentimento=True
    )

    usuario = autenticar_usuario(
        "cliente@teste.com", "SenhaTeste123", banco_teste
    )

    assert usuario is not None
    assert usuario["tipo_usuario"] == "cliente"
    assert "senha_hash" not in usuario


def test_login_invalido(banco_teste):
    cadastrar_usuario(
        "Cliente Teste", "cliente@teste.com", "SenhaTeste123",
        caminho=banco_teste, consentimento=True
    )

    usuario = autenticar_usuario(
        "cliente@teste.com", "SenhaErrada", banco_teste
    )

    assert usuario is None


def test_cadastro_sem_consentimento(banco_teste):
    sucesso, mensagem = cadastrar_usuario(
        "Cliente Teste", "cliente@teste.com", "SenhaTeste123",
        caminho=banco_teste, consentimento=False
    )

    assert sucesso is False

    with closing(conectar(banco_teste)) as conexao:
        total = conexao.execute(
            "SELECT COUNT(*) FROM usuarios"
        ).fetchone()[0]

        assert total == 0


def test_protecao_senha(banco_teste):
    senha = "SenhaTeste123"

    cadastrar_usuario(
        "Cliente Teste", "cliente@teste.com", senha,
        caminho=banco_teste, consentimento=True
    )

    with closing(conectar(banco_teste)) as conexao:
        registro = conexao.execute(
            "SELECT senha_hash FROM usuarios"
        ).fetchone()[0]

        assert registro != senha
        assert len(registro) == 97