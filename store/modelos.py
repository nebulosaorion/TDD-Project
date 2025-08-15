from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, field_validator
from bson import ObjectId

class ProdutoIn(BaseModel):
    nome: str = Field(..., min_length=2, max_length=120)
    preco: float = Field(..., gt=0)
    descricao: Optional[str] = Field(None, max_length=500)

class ProdutoOut(ProdutoIn):
    id: str
    created_at: datetime
    updated_at: datetime

    @classmethod
    def from_mongo(cls, data: dict):
        """Converte dados do MongoDB para ProdutoOut"""
        data['id'] = str(data['_id'])
        return cls(**data)

class AtualizacaoProduto(BaseModel):
    nome: Optional[str] = Field(None, min_length=2, max_length=120)
    preco: Optional[float] = Field(None, gt=0)
    descricao: Optional[str] = Field(None, max_length=500)
    updated_at: Optional[datetime] = None

    @field_validator("updated_at")
    @classmethod
    def validar_updated_at(cls, v: Optional[datetime]):
        return v or datetime.now()