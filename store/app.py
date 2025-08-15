from fastapi import FastAPI
from .db import conectar, desconectar
from .controladores import router as produtos_router
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Store API",
    version="0.1.0",
    description="API educativa com FastAPI e MongoDB"
)

@app.on_event("startup")
async def startup():
    logger.info("Iniciando aplicação...")
    await conectar()

@app.on_event("shutdown")
async def shutdown():
    logger.info("Encerrando aplicação...")
    await desconectar()

app.include_router(produtos_router)