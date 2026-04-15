#!/bin/bash
# Script para iniciar a API REST do Video Converter on Linux/macOS
# Autor: Video Converter
# Versao: 1.0

clear
echo "==============================================="
echo "    VIDEO CONVERTER - API REST"
echo "==============================================="
echo ""

# Verificar se Python esta instalado
if ! command -v python3 &> /dev/null; then
    echo "[ERRO] Python 3 nao encontrado!"
    echo "Instalacao do Python em: https://www.python.org"
    exit 1
fi

# Verificar se FFmpeg esta instalado
if ! command -v ffmpeg &> /dev/null; then
    echo "[AVISO] FFmpeg nao encontrado!"
    echo "Instalacao do FFmpeg:"
    echo "  - macOS: brew install ffmpeg"
    echo "  - Ubuntu/Debian: sudo apt-get install ffmpeg"
    echo "  - Fedora/RHEL: sudo dnf install ffmpeg"
    echo ""
fi

# Criar ambiente virtual se nao existir
if [ ! -f "venv/bin/activate" ]; then
    echo "[*] Criando ambiente virtual..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERRO] Falha ao criar ambiente virtual!"
        exit 1
    fi
    echo "[OK] Ambiente virtual criado!"
fi

# Ativar ambiente virtual
echo "[*] Ativando ambiente virtual..."
source venv/bin/activate

# Instalar dependencias
echo "[*] Verificando dependencias..."
pip install -q Flask==2.3.0 Flask-CORS==4.0.0

# Rodar a API
echo ""
echo "[*] Iniciando API REST..."
echo ""
echo "==============================================="
echo "    Acesse: http://127.0.0.1:5000/"
echo "    Pressione Ctrl+C para parar"
echo "==============================================="
echo ""

python src/api.py

