import pytest
from contextlib import closing
from database import conectar
from auth import gerar_hash, verificar_senha, autenticar_usuario

from fidelidade import (
    registrar_compra,
    consultar_saldo,
    consultar_historico,
    resgatar_recompensa,
    cancelar_compra
)


@pytest.fixture
def dados_seguranca(banco_teste):
    with closing(conectar(banco_teste)) as conexao:
        conexao.executemany("""
            INSERT INTO usuarios
            (id_usuario, nome, email, senha_hash, tipo_usuario)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (1, "Cliente A", "clientea@teste.com",
             gerar_hash("SenhaTeste123"), "cliente"),

            (2, "Atendente", "atendente@teste.com",
             gerar_hash("SenhaTeste123"), "atendente"),

            (3, "Cliente B", "clienteb@teste.com",
             gerar_hash("SenhaTeste123"), "cliente")
        ])

        conexao.execute("""
            INSERT INTO unidades
            (id_unidade, nome, cidade)
            VALUES (1, 'Unidade Recife', 'Recife')
        """)

        conexao.execute("""
            INSERT INTO recompensas
            (id_recompensa, nome_produto, pontos_necessarios)
            VALUES (1, 'Tapioca', 60)
        """)

        conexao.commit()

    return banco_teste


def test_hash_com_salt():
    senha = "SenhaTeste123"

    hash1 = gerar_hash(senha)
    hash2 = gerar_hash(senha)

    assert hash1 != hash2
    assert hash1 != senha
    assert hash2 != senha


def test_verificacao_senha():
    senha_hash = gerar_hash("SenhaTeste123")

    assert verificar_senha("SenhaTeste123", senha_hash)
    assert not verificar_senha("SenhaErrada", senha_hash)


def test_acesso_saldo_outro_cliente(dados_seguranca):
    with pytest.raises(PermissionError):
        consultar_saldo(1, 3, dados_seguranca)


def test_acesso_historico_outro_cliente(dados_seguranca):
    with pytest.raises(PermissionError):
        consultar_historico(1, 3, dados_seguranca)


def test_cliente_registrar_compra(dados_seguranca):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 1, True, dados_seguranca
    )

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_seguranca) == 0


def test_cliente_cancelar_compra(dados_seguranca):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_seguranca
    )

    assert sucesso is True

    sucesso, _ = cancelar_compra(
        1, 1, dados_seguranca
    )

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_seguranca) == 100


def test_resgate_nao_autorizado(dados_seguranca):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_seguranca
    )

    assert sucesso is True

    sucesso, _ = resgatar_recompensa(
        1, 1, 1, 3, dados_seguranca
    )

    assert sucesso is False
    assert consultar_saldo(1, 1, dados_seguranca) == 100


def test_sql_injection(dados_seguranca):
    usuario = autenticar_usuario(
        "' OR 1=1 --",
        "SenhaTeste123",
        dados_seguranca
    )

    assert usuario is None