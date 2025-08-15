from fastapi import APIRouter, HTTPException, status, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime
from bson import ObjectId
from typing import List

from .modelos import ProdutoIn, ProdutoOut, AtualizacaoProduto
from .db import obter_db

router = APIRouter(prefix="/products", tags=["products"])

@router.post("", response_model=ProdutoOut, status_code=status.HTTP_201_CREATED)
async def criar_produto(produto: ProdutoIn, db: AsyncIOMotorDatabase = Depends(obter_db)):
    now = datetime.now()
    produto_data = produto.model_dump()
    produto_data.update({
        "created_at": now,
        "updated_at": now
    })
    
    try:
        result = await db.products.insert_one(produto_data)
        return ProdutoOut.from_mongo({**produto_data, "_id": result.inserted_id})
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erro ao criar produto: {str(e)}"
        )

@router.get("", response_model=List[ProdutoOut])
async def listar_produtos(
    min_price: float = None,
    max_price: float = None,
    db: AsyncIOMotorDatabase = Depends(obter_db)
):
    query = {}
    if min_price is not None or max_price is not None:
        query["preco"] = {}
        if min_price is not None:
            query["preco"]["$gte"] = min_price
        if max_price is not None:
            query["preco"]["$lte"] = max_price
    
    produtos = []
    async for produto in db.products.find(query):
        produtos.append(ProdutoOut.from_mongo(produto))
    return produtos

@router.get("/{id}", response_model=ProdutoOut)
async def obter_produto(id: str, db: AsyncIOMotorDatabase = Depends(obter_db)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID inválido")
    
    produto = await db.products.find_one({"_id": ObjectId(id)})
    if not produto:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")
    
    return ProdutoOut.from_mongo(produto)

@router.patch("/{id}", response_model=ProdutoOut)
async def atualizar_produto(
    id: str,
    atualizacao: AtualizacaoProduto,
    db: AsyncIOMotorDatabase = Depends(obter_db)
):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID inválido")
    
    update_data = atualizacao.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Nenhum dado para atualizar")
    
    update_data["updated_at"] = datetime.now()
    
    result = await db.products.update_one(
        {"_id": ObjectId(id)},
        {"$set": update_data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")
    
    produto = await db.products.find_one({"_id": ObjectId(id)})
    return ProdutoOut.from_mongo(produto)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_produto(id: str, db: AsyncIOMotorDatabase = Depends(obter_db)):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="ID inválido")
    
    result = await db.products.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")