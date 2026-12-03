import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing
from time import perf_counter

from locust import User, task, between, events
from gevent import get_hub

PASTA_SISTEMA = Path(__file__).resolve().parents[1] / "Sistema"
sys.path.insert(0, str(PASTA_SISTEMA))

from database import criar_tabelas, conectar
from auth import gerar_hash
from fidelidade import (
    registrar_compra,
    consultar_saldo,
    consultar_historico
)

pasta_temporaria = None
banco = None


@events.test_start.add_listener
def preparar_banco(environment, **kwargs):
    global pasta_temporaria, banco

    pasta_temporaria = TemporaryDirectory()
    banco = Path(pasta_temporaria.name) / "carga.db"

    criar_tabelas(banco)

    get_hub().threadpool.maxsize = 50

    with closing(conectar(banco)) as conexao:
        conexao.executemany("""
            INSERT INTO usuarios
            (id_usuario, nome, email, senha_hash, tipo_usuario)
            VALUES (?, ?, ?, ?, ?)
        """, [
            (1, "Cliente Carga", "carga@teste.com",
             gerar_hash("SenhaTeste123"), "cliente"),

            (2, "Atendente", "atendente@teste.com",
             gerar_hash("SenhaTeste123"), "atendente")
        ])

        conexao.execute("""
            INSERT INTO unidades
            (id_unidade, nome, cidade)
            VALUES (1, 'Unidade Recife', 'Recife')
        """)

        conexao.commit()

    for codigo in range(1, 21):
        sucesso, mensagem = registrar_compra(
            codigo, 1, 1, 10000, 2, True, banco
        )

        if not sucesso:
            raise RuntimeError(mensagem)


@events.test_stop.add_listener
def limpar_banco(environment, **kwargs):
    if pasta_temporaria is not None:
        pasta_temporaria.cleanup()


class UsuarioFidelidade(User):
    wait_time = between(0.1, 0.5)

    def medir_operacao(self, nome, funcao, validar):
        inicio = perf_counter()
        erro = None

        try:
            resultado = get_hub().threadpool.apply(
                funcao, (1, 1, banco)
            )

            if not validar(resultado):
                raise ValueError("Resultado incorreto.")

        except Exception as exc:
            erro = exc

        self.environment.events.request.fire(
            request_type="SQLite",
            name=nome,
            response_time=(perf_counter() - inicio) * 1000,
            response_length=0,
            exception=erro,
            context={}
        )

    @task(2)
    def consultar_pontos(self):
        self.medir_operacao(
            "Consulta de saldo",
            consultar_saldo,
            lambda resultado: resultado == 2000
        )

    @task(1)
    def consultar_movimentacoes(self):
        self.medir_operacao(
            "Consulta de historico",
            consultar_historico,
            lambda resultado: len(resultado) == 20
        )