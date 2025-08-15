from typing import Optional
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from .config import config
import logging

logger = logging.getLogger(__name__)

_cliente: Optional[AsyncIOMotorClient] = None
_db: Optional[AsyncIOMotorDatabase] = None

async def conectar():
    """Estabelece conexão com o MongoDB"""
    global _cliente, _db
    if _cliente is None:
        try:
            _cliente = AsyncIOMotorClient(config.mongo_uri)
            _db = _cliente[config.mongo_db]
            await _db.command('ping')  # Testa a conexão
            logger.info("Conexão com MongoDB estabelecida")
        except Exception as e:
            logger.error(f"Erro ao conectar ao MongoDB: {e}")
            raise

async def desconectar():
    """Fecha a conexão com o MongoDB"""
    global _cliente
    if _cliente is not None:
        _cliente.close()
        _cliente = None
        logger.info("Conexão com MongoDB encerrada")

async def verificar_conexao():
    """Verifica e estabelece conexão se necessário"""
    if _db is None:
        await conectar()

def obter_db() -> AsyncIOMotorDatabase:
    """Retorna a instância do banco de dados"""
    assert _db is not None, "Banco não inicializado. Chame conectar() primeiro."
    return _db