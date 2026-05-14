#!/bin/bash

# Create or activate virtual environment with venv
if command -v python3 >/dev/null 2>&1; then
  PYTHON=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON=python
else
  echo "ERROR: Python no está instalado o no está en PATH. Instala Python 3.11+ primero."
  exit 1
fi

if [ ! -d "venv" ]; then
  $PYTHON -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

uvicorn app.main:app --reload
