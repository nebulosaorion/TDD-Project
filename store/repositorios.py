from datetime import datetime
from typing import Optional, List, Dict, Any
from bson import ObjectId
from pymongo.errors import PyMongoError
from motor.motor_asyncio import AsyncIOMotorDatabase

class ErroInsercao(Exception):
    pass

async def criar_produto(db: AsyncIOMotorDatabase, dados: Dict[str, Any]) -> str:
    try:
        dados["created_at"] = datetime.utcnow()
        dados["updated_at"] = dados.get("updated_at") or dados["created_at"]
        res = await db.products.insert_one(dados)
        return str(res.inserted_id)
    except PyMongoError as exc:
        raise ErroInsercao(str(exc)) from exc

async def obter_produto(db: AsyncIOMotorDatabase, id_str: str) -> Optional[Dict[str, Any]]:
    doc = await db.products.find_one({"_id": ObjectId(id_str)})
    if not doc:
        return None
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

async def listar_produtos(db: AsyncIOMotorDatabase, min_price: Optional[float], max_price: Optional[float]) -> List[Dict[str, Any]]:
    filtro = {}
    if min_price is not None or max_price is not None:
        faixa = {}
        if min_price is not None:
            faixa["$gt"] = float(min_price)
        if max_price is not None:
            faixa["$lt"] = float(max_price)
        filtro["preco"] = faixa
    cursor = db.products.find(filtro).sort("created_at", 1)
    itens = []
    async for doc in cursor:
        doc["id"] = str(doc["_id"])
        del doc["_id"]
        itens.append(doc)
    return itens

async def atualizar_produto(db: AsyncIOMotorDatabase, id_str: str, atualizacoes: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    # Sempre atualiza updated_at para agora, a menos que um valor explícito seja enviado.
    atualizacoes = {k: v for k, v in atualizacoes.items() if v is not None}
    atualizacoes["updated_at"] = atualizacoes.get("updated_at") or datetime.utcnow()
    res = await db.products.find_one_and_update(
        {"_id": ObjectId(id_str)},
        {"$set": atualizacoes},
        return_document=True,
    )
    if not res:
        return None
    res["id"] = str(res["_id"])
    del res["_id"]
    return res

async def excluir_produto(db: AsyncIOMotorDatabase, id_str: str) -> bool:
    res = await db.products.delete_one({"_id": ObjectId(id_str)})
    return res.deleted_count == 1
