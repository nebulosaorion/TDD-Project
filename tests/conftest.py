import pytest
import pytest_asyncio
from store.db import verificar_conexao, desconectar
from store.app import app
from httpx import AsyncClient
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.fixture(autouse=True)
async def db_connection():
    """Fixture para gerenciar conexão com o banco de dados"""
    await verificar_conexao()
    yield
    await desconectar()

@pytest_asyncio.fixture
async def client():
    """Fixture para testes HTTP"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture(autouse=True)
def enable_logging():
    """Habilita logging durante os testes"""
    logging.basicConfig(level=logging.DEBUG)