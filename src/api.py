#!/usr/bin/env python3
"""
API REST para Video Converter
Fornece endpoints para gerenciar conversões de vídeo via interface web
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import subprocess
import os
import json
import logging
from pathlib import Path
from datetime import datetime
import threading
import queue

# Configuração
app = Flask(__name__)
CORS(app)

# Diretórios
BASE_DIR = Path(__file__).parent.parent
INPUT_DIR = BASE_DIR / 'input'
OUTPUT_DIR = BASE_DIR / 'output'
TEMPLATE_DIR = BASE_DIR / 'web'

# Criar diretórios se não existirem
INPUT_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Fila de conversões
conversion_queue = queue.Queue()
current_conversion = None

# Extensões suportadas
SUPPORTED_EXTENSIONS = {'.mkv', '.avi', '.mov', '.flv', '.webm', '.wmv', '.m4v', '.3gp', '.ts', '.mts', '.mp4'}


@app.route('/')
def index():
    """Página inicial"""
    return send_file(TEMPLATE_DIR / 'index.html')


@app.route('/api/videos', methods=['GET'])
def get_videos():
    """Lista arquivos de vídeo disponíveis"""
    try:
        files = []
        
        # Arquivos de entrada (não convertidos)
        for file in INPUT_DIR.iterdir():
            if file.is_file() and file.suffix.lower() in SUPPORTED_EXTENSIONS:
                output_file = OUTPUT_DIR / f"{file.stem}.mp4"
                files.append({
                    'name': file.name,
                    'path': file.name,
                    'size': get_file_size(file),
                    'converted': output_file.exists(),
                    'created': datetime.fromtimestamp(file.stat().st_ctime).isoformat(),
                    'type': 'input'
                })
        
        # Arquivos de saída (já convertidos)
        for file in OUTPUT_DIR.iterdir():
            if file.is_file() and file.suffix.lower() == '.mp4':
                files.append({
                    'name': file.name,
                    'path': file.name,
                    'size': get_file_size(file),
                    'converted': True,
                    'created': datetime.fromtimestamp(file.stat().st_ctime).isoformat(),
                    'type': 'output'
                })
        
        return jsonify({'success': True, 'videos': files})
    except Exception as e:
        logger.error(f"Erro ao listar vídeos: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/convert', methods=['POST'])
def convert_video():
    """Inicia conversão de um vídeo"""
    try:
        data = request.json
        filename = data.get('filename')
        preset = data.get('preset', 'medium')
        quality = data.get('quality', 23)
        
        input_file = INPUT_DIR / filename
        
        if not input_file.exists():
            return jsonify({'success': False, 'error': 'Arquivo não encontrado'}), 404
        
        # Inicia conversão em thread separada
        output_file = OUTPUT_DIR / f"{input_file.stem}.mp4"
        thread = threading.Thread(
            target=convert_file_worker,
            args=(input_file, output_file, preset, quality, filename)
        )
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'success': True,
            'message': f'Conversão iniciada para {filename}',
            'filename': filename
        })
    except Exception as e:
        logger.error(f"Erro ao iniciar conversão: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


def convert_file_worker(input_file, output_file, preset, quality, filename):
    """Worker para conversão em background"""
    try:
        logger.info(f"Iniciando conversão: {filename}")
        
        cmd = [
            'ffmpeg',
            '-i', str(input_file),
            '-c:v', 'libx264',
            '-preset', preset,
            '-crf', str(quality),
            '-c:a', 'aac',
            '-b:a', '192k',
            '-y',
            str(output_file)
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info(f"✓ Conversão concluída: {filename}")
        else:
            logger.error(f"✗ Erro na conversão de {filename}: {result.stderr}")
    except Exception as e:
        logger.error(f"✗ Exceção ao converter {filename}: {e}")


@app.route('/api/download/<filename>', methods=['GET'])
def download_video(filename):
    """Faz download de um vídeo convertido"""
    try:
        file_path = OUTPUT_DIR / filename
        
        if not file_path.exists():
            return jsonify({'error': 'Arquivo não encontrado'}), 404
        
        return send_file(file_path, as_attachment=True, download_name=filename)
    except Exception as e:
        logger.error(f"Erro ao fazer download: {e}")
        return jsonify({'error': str(e)}), 500


@app.route('/api/delete/<type>/<filename>', methods=['DELETE'])
def delete_video(type, filename):
    """Deleta um arquivo de vídeo"""
    try:
        if type == 'input':
            file_path = INPUT_DIR / filename
        elif type == 'output':
            file_path = OUTPUT_DIR / filename
        else:
            return jsonify({'success': False, 'error': 'Tipo inválido'}), 400
        
        if not file_path.exists():
            return jsonify({'success': False, 'error': 'Arquivo não encontrado'}), 404
        
        file_path.unlink()
        logger.info(f"Arquivo deletado: {filename}")
        
        return jsonify({'success': True, 'message': f'{filename} foi deletado'})
    except Exception as e:
        logger.error(f"Erro ao deletar vídeo: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/status', methods=['GET'])
def get_status():
    """Retorna status do sistema"""
    try:
        # Verificar FFmpeg
        ffmpeg_available = check_ffmpeg()
        
        # Contar arquivos
        input_count = len(list(INPUT_DIR.glob('*')))
        output_count = len(list(OUTPUT_DIR.glob('*')))
        
        return jsonify({
            'success': True,
            'ffmpeg_available': ffmpeg_available,
            'input_count': input_count,
            'output_count': output_count
        })
    except Exception as e:
        logger.error(f"Erro ao obter status: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


def check_ffmpeg():
    """Verifica se FFmpeg está instalado"""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        return True
    except:
        return False


def get_file_size(file_path):
    """Retorna tamanho do arquivo em formato legível"""
    size = file_path.stat().st_size
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} TB"


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
