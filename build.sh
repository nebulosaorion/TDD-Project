#!/bin/bash
set -e

# Instala dependências do Poetry ou do requirements.txt
if [ -f "pyproject.toml" ]; then
    pip install poetry
    poetry install --no-root
else
    pip install -r requirements.txt
fi