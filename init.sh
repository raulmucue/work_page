#!/bin/bash

echo "🎵 AudioStudio - Inicialización"
echo "================================"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Install Frontend
echo -e "${BLUE}📦 Instalando dependencias del frontend...${NC}"
cd frontend
npm install
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Frontend instalado${NC}"
else
    echo "Error instalando frontend"
    exit 1
fi

# Install Backend
echo -e "${BLUE}📦 Instalando dependencias del backend...${NC}"
cd ../backend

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
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Backend instalado${NC}"
else
    echo "Error instalando backend"
    exit 1
fi

# Create .env file
if [ ! -f .env ]; then
    echo -e "${BLUE}⚙️  Creando archivo .env...${NC}"
    cp .env.example .env
    echo -e "${GREEN}✓ Archivo .env creado${NC}"
    echo -e "${BLUE}⚠️  Importante: Actualiza los valores en backend/.env (especialmente SMTP)${NC}"
fi

cd ..

echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}✓ Instalación completada!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo -e "${BLUE}Para empezar:${NC}"
echo ""
echo "Frontend:"
echo "  cd frontend && npm run dev"
echo "  → http://localhost:4321"
echo ""
echo "Backend:"
echo "  cd backend && pipenv run uvicorn app.main:app --reload"
echo "  → http://localhost:8000/docs"
echo ""
