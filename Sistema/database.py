import sqlite3
from pathlib import Path
from contextlib import closing

DB_PATH = Path(__file__).resolve().parent / "fidelidade.db"


def conectar(caminho=DB_PATH):
    conexao = sqlite3.connect(caminho)
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao


def criar_tabelas(caminho=DB_PATH):
    with closing(conectar(caminho)) as conexao:
        conexao.executescript("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                senha_hash TEXT NOT NULL,
                tipo_usuario TEXT NOT NULL
                    CHECK (tipo_usuario IN
                    ('cliente', 'atendente', 'administrador'))
            );

            CREATE TABLE IF NOT EXISTS unidades (
                id_unidade INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cidade TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS compras (
                id_compra INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                id_unidade INTEGER NOT NULL,
                data_compra TEXT DEFAULT CURRENT_TIMESTAMP,
                valor INTEGER NOT NULL CHECK (valor > 0),
                status_pagamento TEXT NOT NULL
                    CHECK (status_pagamento IN
                    ('aprovado', 'recusado')),
                status_compra TEXT NOT NULL
                    CHECK (status_compra IN
                    ('concluida', 'cancelada', 'recusada')),
                FOREIGN KEY (id_cliente)
                    REFERENCES usuarios(id_usuario),
                FOREIGN KEY (id_unidade)
                    REFERENCES unidades(id_unidade)
            );

            CREATE TABLE IF NOT EXISTS recompensas (
                id_recompensa INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_produto TEXT NOT NULL,
                pontos_necessarios INTEGER NOT NULL
                    CHECK (pontos_necessarios > 0),
                disponivel INTEGER NOT NULL DEFAULT 1
                    CHECK (disponivel IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS movimentacoes (
                id_movimentacao INTEGER PRIMARY KEY AUTOINCREMENT,
                id_cliente INTEGER NOT NULL,
                id_unidade INTEGER NOT NULL,
                id_compra INTEGER,
                id_recompensa INTEGER,
                tipo_movimentacao TEXT NOT NULL
                    CHECK (tipo_movimentacao IN
                    ('credito', 'resgate', 'estorno')),
                quantidade_pontos INTEGER NOT NULL,
                data_movimentacao TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_cliente)
                    REFERENCES usuarios(id_usuario),
                FOREIGN KEY (id_unidade)
                    REFERENCES unidades(id_unidade),
                FOREIGN KEY (id_compra)
                    REFERENCES compras(id_compra),
                FOREIGN KEY (id_recompensa)
                    REFERENCES recompensas(id_recompensa)
            );

            CREATE UNIQUE INDEX IF NOT EXISTS pontos_sem_duplicidade
            ON movimentacoes (id_compra, tipo_movimentacao)
            WHERE tipo_movimentacao IN ('credito', 'estorno');
        """)
        colunas = [
            coluna["name"]
            for coluna in conexao.execute(
                "PRAGMA table_info(usuarios)"
            ).fetchall()
        ]

        if "consentimento" not in colunas:
            conexao.execute("""
                ALTER TABLE usuarios
                ADD COLUMN consentimento INTEGER
                NOT NULL DEFAULT 0
            """)

        if "data_consentimento" not in colunas:
            conexao.execute("""
                ALTER TABLE usuarios
                ADD COLUMN data_consentimento TEXT
            """)
        conexao.commit()


if __name__ == "__main__":
    criar_tabelas()
    print("Banco de dados criado com sucesso!")