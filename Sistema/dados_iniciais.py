from contextlib import closing
from getpass import getpass
from database import conectar, criar_tabelas
from auth import gerar_hash


def inserir_dados_iniciais():
    criar_tabelas()

    with closing(conectar()) as conexao:

        unidades = [
            (1, "Raízes do Nordeste - Recife", "Recife"),
            (2, "Raízes do Nordeste - Tatuí", "Tatuí"),
            (3, "Raízes do Nordeste - São Paulo", "São Paulo")
        ]

        conexao.executemany("""
            INSERT OR IGNORE INTO unidades
            (id_unidade, nome, cidade)
            VALUES (?, ?, ?)
        """, unidades)

        recompensas = [
            (1, "Suco natural", 30),
            (2, "Tapioca", 60),
            (3, "Cuscuz", 80),
            (4, "Bolo de milho", 100),
            (5, "Combo café da manhã", 150)
        ]

        conexao.executemany("""
            INSERT OR IGNORE INTO recompensas
            (id_recompensa, nome_produto, pontos_necessarios)
            VALUES (?, ?, ?)
        """, recompensas)

        usuarios = [
            ("Administrador", "admin@raizes.test", "administrador"),
            ("Atendente", "atendente@raizes.test", "atendente")
        ]

        for nome, email, tipo in usuarios:
            existente = conexao.execute("""
                SELECT tipo_usuario FROM usuarios WHERE email = ?
            """, (email,)).fetchone()

            if existente:
                if existente["tipo_usuario"] != tipo:
                    raise ValueError("Conflito de perfil de usuário.")
                continue

            senha = getpass(f"Crie uma senha para {nome}: ")

            while len(senha) < 8:
                senha = getpass("Informe pelo menos 8 caracteres: ")

            conexao.execute("""
                INSERT INTO usuarios
                (nome, email, senha_hash, tipo_usuario)
                VALUES (?, ?, ?, ?)
            """, (nome, email, gerar_hash(senha), tipo))

        conexao.commit()

    print("Dados iniciais cadastrados com sucesso!")


if __name__ == "__main__":
    inserir_dados_iniciais()