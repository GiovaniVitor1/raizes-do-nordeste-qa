import pytest

from fidelidade import calcular_pontos
from pagamento import processar_pagamento


def test_calcular_pontos():
    assert calcular_pontos(10000) == 100


def test_calcular_pontos_com_centavos():
    assert calcular_pontos(5090) == 50


def test_compra_menor_que_um_real():
    assert calcular_pontos(50) == 0


def test_valor_zero():
    with pytest.raises(ValueError):
        calcular_pontos(0)


def test_valor_negativo():
    with pytest.raises(ValueError):
        calcular_pontos(-100)


def test_pagamento_aprovado():
    resultado = processar_pagamento(10000, True)
    assert resultado["status"] == "aprovado"


def test_pagamento_recusado():
    resultado = processar_pagamento(10000, False)
    assert resultado["status"] == "recusado"


def test_pagamento_valor_invalido():
    resultado = processar_pagamento(0)
    assert resultado["status"] == "recusado"