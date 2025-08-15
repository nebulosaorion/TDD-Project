# Store API — FastAPI + MongoDB (Motor) + Pytest (TDD)

Projeto educativo baseado no enunciado do repositório `digitalinnovationone/store_api`.

## Como usar (Poetry)
```bash
# 1) Instale o Poetry (ou use uv/pyenv conforme sua preferência)
# 2) Crie o venv e instale dependências
poetry install

# 3) Copie o .env de exemplo e ajuste
cp .env.example .env

# 4) Suba o MongoDB via Docker
docker compose up -d

# 5) Rode os testes (ciclo TDD)
poetry run pytest -q

# 6) Suba a API
poetry run uvicorn store.app:app --reload
```

## Endpoints
- `POST /products` — cria produto
- `GET /products` — lista produtos (suporta filtro de preço: `min_price`, `max_price`)
- `GET /products/{id}` — detalhe por id
- `PATCH /products/{id}` — atualização parcial
- `DELETE /products/{id}` — exclui produto

### Regras/Desafio
- Mapear exceção de erro de inserção no create e tratá-la na controller (retornar 500 c/ mensagem amigável).
- No `PATCH`, retornar **404** quando o produto não existir e tratar na controller.
- Ao alterar um dado, `updated_at` deve ser o *agora* (ou permitir envio explícito para testes).

## Scripts úteis
- `make test` — roda testes
- `make lint` — ruff + mypy (opcional)
- `make run` — uvicorn


