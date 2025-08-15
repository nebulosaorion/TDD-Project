import pytest
from store.db import obter_db
from store.modelos import ProdutoIn, ProdutoOut
from datetime import datetime

@pytest.mark.asyncio
async def test_fluxo_crud_basico():
    db = obter_db()
    
    # Create
    produto_data = {
        "nome": "Mouse",
        "preco": 150.0,
        "descricao": "Mouse sem fio",
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    result = await db.products.insert_one(produto_data)
    
    # Read
    produto_db = await db.products.find_one({"_id": result.inserted_id})
    produto = ProdutoOut.from_mongo(produto_db)
    assert produto.nome == "Mouse"
    
    # Cleanup
    await db.products.delete_one({"_id": result.inserted_id})