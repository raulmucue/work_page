@echo off
REM AudioStudio - Inicialización

echo.
echo 🎵 AudioStudio - Inicializacion
echo ================================
echo.

REM Install Frontend
echo Instalando dependencias del frontend...
cd frontend
call npm install
if %ERRORLEVEL% NEQ 0 (
    echo Error instalando frontend
    exit /b 1
)
echo ✓ Frontend instalado
echo.

REM Install Backend
echo Instalando dependencias del backend...
cd ../backend

set PYTHON=python
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    py -3 --version >nul 2>&1
    if %ERRORLEVEL% EQU 0 (
        set PYTHON=py -3
    ) else (
        echo ERROR: Python no está instalado o no está en PATH. Instala Python 3.11+ primero.
        exit /b 1
    )
)

if not exist venv (
    %PYTHON% -m venv venv
)

call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo Error instalando backend
    exit /b 1
)
echo ✓ Backend instalado
echo.

REM Create .env file
if not exist .env (
    echo Creando archivo .env...
    copy .env.example .env
    echo ✓ Archivo .env creado
    echo ⚠️  Importante: Actualiza los valores en backend\.env (especialmente SMTP)
)

cd ..

echo.
echo ================================
echo ✓ Instalacion completada!
echo ================================
echo.
echo Para empezar:
echo.
echo Frontend:
echo   cd frontend ^&^& npm run dev
echo   → http://localhost:4321
echo.
echo Backend:
echo   cd backend ^&^& pipenv run uvicorn app.main:app --reload
echo   → http://localhost:8000/docs
echo.
pause
