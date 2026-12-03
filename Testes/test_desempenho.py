from time import perf_counter
from statistics import mean

from fidelidade import (
    registrar_compra,
    consultar_saldo,
    consultar_historico
)

from test_integracao_fidelidade import dados_teste


def test_desempenho_consulta_saldo(dados_teste):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    assert sucesso is True

    tempos = []

    for _ in range(30):
        inicio = perf_counter()

        saldo = consultar_saldo(1, 1, dados_teste)

        tempos.append(perf_counter() - inicio)

        assert saldo == 100

    print("\n--- DESEMPENHO: CONSULTA DE SALDO ---")
    print(f"Consultas realizadas: {len(tempos)}")
    print(f"Tempo minimo: {min(tempos):.6f} s")
    print(f"Tempo medio: {mean(tempos):.6f} s")
    print(f"Tempo maximo: {max(tempos):.6f} s")

    assert max(tempos) <= 2.0


def test_desempenho_consulta_historico(dados_teste):
    sucesso, _ = registrar_compra(
        1, 1, 1, 10000, 2, True, dados_teste
    )

    assert sucesso is True

    tempos = []

    for _ in range(30):
        inicio = perf_counter()

        historico = consultar_historico(1, 1, dados_teste)

        tempos.append(perf_counter() - inicio)

        assert len(historico) == 1

    print("\n--- DESEMPENHO: CONSULTA DE HISTORICO ---")
    print(f"Consultas realizadas: {len(tempos)}")
    print(f"Tempo minimo: {min(tempos):.6f} s")
    print(f"Tempo medio: {mean(tempos):.6f} s")
    print(f"Tempo maximo: {max(tempos):.6f} s")

    assert max(tempos) <= 2.0