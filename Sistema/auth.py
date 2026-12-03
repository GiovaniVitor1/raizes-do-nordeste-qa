import hashlib
import secrets
import hmac
import sqlite3
import re
from contextlib import closing
from database import conectar, DB_PATH


def gerar_hash(senha):
    salt = secrets.token_hex(16)

    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return f"{salt}${senha_hash}"


def verificar_senha(senha, hash_salvo):
    salt, senha_hash = hash_salvo.split("$")

    novo_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode(),
        bytes.fromhex(salt),
        600000
    ).hex()

    return hmac.compare_digest(novo_hash, senha_hash)


def cadastrar_usuario(nome, email, senha, caminho=DB_PATH,
                      consentimento=False):

    if consentimento is not True:
        return False, "Confirme o consentimento para continuar."
    nome = nome.strip()
    email = email.strip().lower()

    if not nome:
        return False, "Informe o nome."

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "E-mail inválido."

    if len(senha) < 8:
        return False, "A senha deve ter pelo menos 8 caracteres."

    try:
        with closing(conectar(caminho)) as conexao:
            conexao.execute("""
                INSERT INTO usuarios
                (nome, email, senha_hash, tipo_usuario,
                 consentimento, data_consentimento)
                VALUES (?, ?, ?, ?, 1, CURRENT_TIMESTAMP)
            """, (nome, email, gerar_hash(senha), "cliente"))

            conexao.commit()

        return True, "Usuário cadastrado com sucesso!"

    except sqlite3.IntegrityError:
        return False, "E-mail já cadastrado."


def autenticar_usuario(email, senha, caminho=DB_PATH):
    email = email.strip().lower()

    with closing(conectar(caminho)) as conexao:
        usuario = conexao.execute("""
            SELECT * FROM usuarios WHERE email = ?
        """, (email,)).fetchone()

    if usuario and verificar_senha(senha, usuario["senha_hash"]):
        return {
            "id_usuario": usuario["id_usuario"],
            "nome": usuario["nome"],
            "email": usuario["email"],
            "tipo_usuario": usuario["tipo_usuario"]
        }

    return None