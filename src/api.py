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

# Diretórios
BASE_DIR = Path(__file__).parent.parent
INPUT_DIR = BASE_DIR / 'input'
OUTPUT_DIR = BASE_DIR / 'output'
TEMPLATE_DIR = BASE_DIR / 'web'

# Configuração
app = Flask(__name__)
CORS(app)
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


@app.route('/style.css')
def style_css():
    """Serve o arquivo CSS"""
    return send_file(TEMPLATE_DIR / 'style.css', mimetype='text/css')


@app.route('/script.js')
def script_js():
    """Serve o arquivo JavaScript"""
    return send_file(TEMPLATE_DIR / 'script.js', mimetype='application/javascript')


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
            if file.is_file() and file.suffix.lower() in ['.mp4', '.mp3']:
                files.append({
                    'name': file.name,
                    'path': file.name,
                    'size': get_file_size(file),
                    'converted': True,
                    'created': datetime.fromtimestamp(file.stat().st_ctime).isoformat(),
                    'type': 'output',
                    'format': file.suffix[1:].upper()  # MP4 or MP3
                })
        
        return jsonify({'success': True, 'videos': files})
    except Exception as e:
        logger.error(f"Erro ao listar vídeos: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/upload', methods=['POST'])
def upload_video():
    """Faz upload de um vídeo"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'Nenhum arquivo enviado'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'Nome de arquivo vazio'}), 400
        
        # Validar extensão
        if not file.filename:
            return jsonify({'success': False, 'error': 'Arquivo inválido'}), 400
            
        ext = '.' + file.filename.split('.')[-1].lower()
        if ext not in SUPPORTED_EXTENSIONS:
            return jsonify({'success': False, 'error': f'Formato não suportado: {ext}'}), 400
        
        # Verificar tamanho (limite de 5GB)
        file.seek(0, 2)  # Ir para o final do arquivo
        size = file.tell()
        file.seek(0)  # Voltar ao início
        
        if size > 5 * 1024 * 1024 * 1024:  # 5GB
            return jsonify({'success': False, 'error': 'Arquivo muito grande (máximo 5GB)'}), 400
        
        # Salvar arquivo
        filename = file.filename
        file_path = INPUT_DIR / filename
        
        # Evitar sobrescrever arquivos existentes
        counter = 1
        while file_path.exists():
            name = file_path.stem
            ext = file_path.suffix
            file_path = INPUT_DIR / f"{name}_{counter}{ext}"
            filename = file_path.name
            counter += 1
        
        file.save(file_path)
        logger.info(f"Arquivo enviado: {filename}")
        
        return jsonify({
            'success': True, 
            'message': f'Arquivo {filename} enviado com sucesso',
            'filename': filename
        })
    except Exception as e:
        logger.error(f"Erro ao fazer upload: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/convert', methods=['POST'])
def convert_video():
    """Inicia conversão de um vídeo"""
    try:
        data = request.json
        filename = data.get('filename')
        preset = data.get('preset', 'medium')
        quality = data.get('quality', 23)
        format_type = data.get('format', 'mp4')  # Novo parâmetro
        
        if format_type not in ['mp4', 'mp3']:
            return jsonify({'success': False, 'error': 'Formato inválido. Use mp4 ou mp3'}), 400
        
        input_file = INPUT_DIR / filename
        
        if not input_file.exists():
            return jsonify({'success': False, 'error': 'Arquivo não encontrado'}), 404
        
        # Inicia conversão em thread separada
        if format_type == 'mp4':
            output_file = OUTPUT_DIR / f"{input_file.stem}.mp4"
        else:
            output_file = OUTPUT_DIR / f"{input_file.stem}.mp3"
        
        thread = threading.Thread(
            target=convert_file_worker,
            args=(input_file, output_file, preset, quality, filename, format_type)
        )
        thread.daemon = True
        thread.start()
        
        return jsonify({
            'success': True,
            'message': f'Conversão iniciada para {filename} ({format_type.upper()})',
            'filename': filename,
            'format': format_type
        })
    except Exception as e:
        logger.error(f"Erro ao iniciar conversão: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


def convert_file_worker(input_file, output_file, preset, quality, filename, format_type='mp4'):
    """Worker para conversão em background"""
    try:
        logger.info(f"Iniciando conversão: {filename} ({format_type.upper()})")
        
        if format_type == 'mp4':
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
        else:  # mp3
            cmd = [
                'ffmpeg',
                '-i', str(input_file),
                '-vn',  # Sem vídeo
                '-acodec', 'libmp3lame',
                '-b:a', '192k',
                '-y',
                str(output_file)
            ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info(f"✓ Conversão concluída: {filename} ({format_type.upper()})")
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
