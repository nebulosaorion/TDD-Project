import pytest
from store.modelos import ProdutoIn
from datetime import datetime

@pytest.mark.asyncio
async def test_create_product(client):
    response = await client.post(
        "/products",
        json={
            "nome": "Monitor 4K",
            "preco": 1999.90,
            "descricao": "Monitor LED 32 polegadas"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == "Monitor 4K"
    assert "id" in data

@pytest.mark.asyncio
async def test_list_products(client):
    # Primeiro cria um produto
    await client.post("/products", json={
        "nome": "Teclado",
        "preco": 250.0
    })
    
    # Testa listagem
    response = await client.get("/products")
    assert response.status_code == 200
    assert len(response.json()) > 0