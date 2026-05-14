@echo off

REM Create or activate virtual environment with venv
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

uvicorn app.main:app --reload
