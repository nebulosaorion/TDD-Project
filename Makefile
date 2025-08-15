.PHONY: test run lint format

test:
	poetry run pytest -q

run:
	poetry run uvicorn store.app:app --reload

lint:
	poetry run ruff check .

format:
	poetry run ruff check . --fix
	poetry run ruff format .
