@echo off
REM Script para iniciar a API REST do Video Converter no Windows
REM Autor: Video Converter
REM Versao: 1.0

setlocal enabledelayedexpansion

color 0A
title Video Converter API - Windows

echo.
echo ===============================================
echo    VIDEO CONVERTER - API REST
echo ===============================================
echo.

REM Verificar se Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Instalacao do Python em: https://www.python.org
    pause
    exit /b 1
)

REM Verificar se FFmpeg esta instalado
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo [AVISO] FFmpeg nao encontrado!
    echo Instalacao do FFmpeg em: https://ffmpeg.org/download.html
    echo.
)

REM Criar ambiente virtual se nao existir
if not exist "venv\Scripts\activate.bat" (
    echo [*] Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        echo [ERRO] Falha ao criar ambiente virtual!
        pause
        exit /b 1
    )
    echo [OK] Ambiente virtual criado!
)

REM Ativar ambiente virtual
echo [*] Ativando ambiente virtual...
call venv\Scripts\activate.bat

REM Instalar dependencias
echo [*] Verificando dependencias...
pip install -q Flask==2.3.0 Flask-CORS==4.0.0

REM Rodar a API
echo.
echo [*] Iniciando API REST...
echo.
echo ===============================================
echo    Acesse: http://127.0.0.1:5000/
echo    Pressione Ctrl+C para parar
echo ===============================================
echo.

python src/api.py

pause

