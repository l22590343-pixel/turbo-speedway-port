#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$REPO_DIR/venv"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Error: python3 no esta instalado." >&2
    exit 1
fi

if [ ! -d "$VENV_DIR" ]; then
    echo "==> Creando entorno virtual..."
    python3 -m venv "$VENV_DIR" || {
        echo "Error: falta python3-venv. Instala con: sudo apt install python3-venv" >&2
        exit 1
    }
fi

echo "==> Instalando dependencias..."
"$VENV_DIR/bin/pip" install --quiet --upgrade pip
"$VENV_DIR/bin/pip" install --quiet -r "$REPO_DIR/requirements.txt"

echo "==> Ejecutando juego..."
exec "$VENV_DIR/bin/python" "$REPO_DIR/main.py"
