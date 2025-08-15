from datetime import datetime, timedelta
import pytest
from pydantic import ValidationError
from store.modelos import ProdutoIn, AtualizacaoProduto

def test_produto_in_valido():
    p = ProdutoIn(nome="Notebook", preco=3500.99, descricao="i5 16GB")
    assert p.nome == "Notebook"
    assert p.preco > 0

def test_produto_in_invalido_preco():
    with pytest.raises(ValidationError):
        ProdutoIn(nome="X", preco=-1)

def test_atualizacao_updated_at_opcional():
    agora = datetime.utcnow()
    u = AtualizacaoProduto(updated_at=agora + timedelta(seconds=1))
    assert u.updated_at > agora
