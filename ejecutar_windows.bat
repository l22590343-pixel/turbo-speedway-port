@echo off
setlocal

set "REPO_DIR=%~dp0"
set "VENV_DIR=%REPO_DIR%venv"

where py >nul 2>nul
if errorlevel 1 (
    where python >nul 2>nul
    if errorlevel 1 (
        echo [ERROR] No se encontro Python en PATH.
        exit /b 1
    )
    set "PY=python"
) else (
    set "PY=py"
)

if not exist "%VENV_DIR%\Scripts\python.exe" (
    echo [1/3] Creando entorno virtual...
    %PY% -m venv "%VENV_DIR%"
    if errorlevel 1 exit /b 1
)

echo [2/3] Instalando dependencias...
"%VENV_DIR%\Scripts\python.exe" -m pip install --quiet --upgrade pip
"%VENV_DIR%\Scripts\python.exe" -m pip install --quiet -r "%REPO_DIR%requirements.txt"
if errorlevel 1 exit /b 1

echo [3/3] Ejecutando juego...
"%VENV_DIR%\Scripts\python.exe" "%REPO_DIR%main.py"
