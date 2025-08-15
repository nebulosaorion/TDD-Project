from typing import Optional, List, Dict, Any
from motor.motor_asyncio import AsyncIOMotorDatabase
from .repositorios import (
    criar_produto, obter_produto, listar_produtos,
    atualizar_produto, excluir_produto, ErroInsercao
)

async def use_criar_produto(db: AsyncIOMotorDatabase, dados: Dict[str, Any]) -> str:
    return await criar_produto(db, dados)

async def use_obter_produto(db: AsyncIOMotorDatabase, id_str: str) -> Optional[Dict[str, Any]]:
    return await obter_produto(db, id_str)

async def use_listar_produtos(db: AsyncIOMotorDatabase, min_price: Optional[float], max_price: Optional[float]) -> List[Dict[str, Any]]:
    return await listar_produtos(db, min_price, max_price)

async def use_atualizar_produto(db: AsyncIOMotorDatabase, id_str: str, atualizacoes: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    return await atualizar_produto(db, id_str, atualizacoes)

async def use_excluir_produto(db: AsyncIOMotorDatabase, id_str: str) -> bool:
    return await excluir_produto(db, id_str)
