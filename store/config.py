from pydantic_settings import BaseSettings

class Configuracao(BaseSettings):
    mongo_uri: str = "mongodb://localhost:27017"
    mongo_db: str = "store_db"

    class Config:
        env_file = ".env"

config = Configuracao()
