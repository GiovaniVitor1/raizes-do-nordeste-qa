import sys
import pytest
from pathlib import Path

PASTA_SISTEMA = Path(__file__).resolve().parents[1] / "Sistema"

sys.path.insert(0, str(PASTA_SISTEMA))

from database import criar_tabelas


@pytest.fixture
def banco_teste(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabelas(caminho)
    return caminho