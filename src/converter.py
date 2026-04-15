#!/usr/bin/env python3
"""
Script para converter arquivos de vídeo para MP4 usando FFmpeg.
Suporta múltiplos formatos de entrada (mkv, avi, mov, flv, webm, etc.)
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple
import argparse
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Extensões de vídeo suportadas para conversão
SUPPORTED_EXTENSIONS = {'.mkv', '.avi', '.mov', '.flv', '.webm', '.wmv', '.m4v', '.3gp', '.ts', '.mts'}
OUTPUT_EXTENSION = '.mp4'


def check_ffmpeg_installed() -> bool:
    """Verifica se FFmpeg está instalado no sistema."""
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def get_video_files(directory: str) -> List[Path]:
    """Obtém lista de arquivos de vídeo no diretório."""
    path = Path(directory)
    video_files = []
    
    for ext in SUPPORTED_EXTENSIONS:
        video_files.extend(path.glob(f'*{ext}'))
    
    return sorted(video_files)


def convert_to_mp4(input_file: Path, output_file: Path, codec: str = 'libx264', 
                   preset: str = 'medium', crf: int = 23) -> bool:
    """
    Converte um arquivo de vídeo para MP4.
    
    Args:
        input_file: Caminho do arquivo de entrada
        output_file: Caminho do arquivo de saída
        codec: Codec de vídeo (padrão: libx264)
        preset: Velocidade de codificação (ultrafast|superfast|veryfast|faster|fast|medium|slow|slower|veryslow)
        crf: Qualidade 0-51, quanto menor melhor (padrão: 23)
    
    Returns:
        True se convertido com sucesso, False caso contrário
    """
    try:
        # Comando FFmpeg
        cmd = [
            'ffmpeg',
            '-i', str(input_file),
            '-c:v', codec,
            '-preset', preset,
            '-crf', str(crf),
            '-c:a', 'aac',
            '-b:a', '192k',
            '-y',  # Sobrescrever arquivo de saída sem perguntar
            str(output_file)
        ]
        
        logger.info(f"Iniciando conversão: {input_file.name}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info(f"✓ Convertido com sucesso: {output_file.name}")
            return True
        else:
            logger.error(f"✗ Erro na conversão de {input_file.name}")
            logger.error(f"Erro: {result.stderr}")
            return False
            
    except Exception as e:
        logger.error(f"✗ Exceção ao converter {input_file.name}: {e}")
        return False


def convert_to_mp3(input_file: Path, output_file: Path, bitrate: str = '192k') -> bool:
    """
    Extrai áudio de um arquivo de vídeo para MP3.
    
    Args:
        input_file: Caminho do arquivo de entrada
        output_file: Caminho do arquivo de saída
        bitrate: Bitrate do áudio (padrão: 192k)
    
    Returns:
        True se convertido com sucesso, False caso contrário
    """
    try:
        # Comando FFmpeg para extração de áudio
        cmd = [
            'ffmpeg',
            '-i', str(input_file),
            '-vn',  # Sem vídeo
            '-acodec', 'libmp3lame',
            '-b:a', bitrate,
            '-y',  # Sobrescrever arquivo de saída sem perguntar
            str(output_file)
        ]
        
        logger.info(f"Iniciando extração de áudio: {input_file.name}")
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            logger.info(f"✓ Áudio extraído com sucesso: {output_file.name}")
            return True
        else:
            logger.error(f"✗ Erro na extração de áudio de {input_file.name}")
            logger.error(f"Erro: {result.stderr}")
            return False
            
    except Exception as e:
        logger.error(f"✗ Exceção ao extrair áudio de {input_file.name}: {e}")
        return False


def main():
    """Função principal."""
    parser = argparse.ArgumentParser(
        description='Converter arquivos de vídeo para MP4',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Exemplos de uso:
  python converter.py                    # Converte todos os vídeos do diretório atual
  python converter.py -d /caminho       # Converte vídeos do diretório especificado
  python converter.py -f arquivo.mkv    # Converte um arquivo específico
  python converter.py -p fast -q 28     # Usa preset 'fast' e qualidade 28
        '''
    )
    
    parser.add_argument('-d', '--directory', default='.', help='Diretório contendo os vídeos (padrão: diretório atual)')
    parser.add_argument('-f', '--file', help='Converter um arquivo específico')
    parser.add_argument('-p', '--preset', default='medium', 
                       choices=['ultrafast', 'superfast', 'veryfast', 'faster', 'fast', 'medium', 'slow', 'slower', 'veryslow'],
                       help='Velocidade de codificação (padrão: medium)')
    parser.add_argument('-q', '--quality', type=int, default=23, metavar='CRF',
                       help='Qualidade 0-51, menor = melhor (padrão: 23)')
    parser.add_argument('-c', '--codec', default='libx264', help='Codec de vídeo (padrão: libx264)')
    parser.add_argument('--format', default='mp4', choices=['mp4', 'mp3'], 
                       help='Formato de saída (padrão: mp4)')
    
    args = parser.parse_args()
    
    # Verificar se FFmpeg está instalado
    if not check_ffmpeg_installed():
        logger.error("FFmpeg não está instalado ou não foi encontrado no PATH")
        logger.error("Por favor, instale FFmpeg para usar este script")
        sys.exit(1)
    
    logger.info("FFmpeg encontrado ✓")
    
    # Converter arquivo específico ou todos do diretório
    if args.file:
        input_path = Path(args.file)
        if not input_path.exists():
            logger.error(f"Arquivo não encontrado: {input_path}")
            sys.exit(1)
        
        if args.format == 'mp4':
            output_path = input_path.with_suffix('.mp4')
        else:  # mp3
            output_path = input_path.with_suffix('.mp3')
        
        if output_path.exists():
            logger.warning(f"Arquivo de saída já existe: {output_path}")
            response = input("Deseja sobrescrever? (s/n): ").lower().strip()
            if response != 's':
                logger.info("Conversão cancelada")
                sys.exit(0)
        
        if args.format == 'mp4':
            success = convert_to_mp4(input_path, output_path, args.codec, args.preset, args.quality)
        else:
            success = convert_to_mp3(input_path, output_path)
        sys.exit(0 if success else 1)
    
    # Converter todos os vídeos do diretório
    directory = Path(args.directory)
    if not directory.exists():
        logger.error(f"Diretório não encontrado: {directory}")
        sys.exit(1)
    
    video_files = get_video_files(str(directory))
    
    if not video_files:
        logger.info("Nenhum arquivo de vídeo encontrado no diretório")
        logger.info(f"Extensões suportadas: {', '.join(sorted(SUPPORTED_EXTENSIONS))}")
        sys.exit(0)
    
    logger.info(f"Encontrados {len(video_files)} arquivo(s) de vídeo")
    logger.info(f"Diretório: {directory.absolute()}")
    logger.info("-" * 60)
    
    converted = 0
    failed = 0
    
    for i, video_file in enumerate(video_files, 1):
        if args.format == 'mp4':
            output_file = video_file.with_suffix('.mp4')
        else:  # mp3
            output_file = video_file.with_suffix('.mp3')
        
        # Pular se já é do formato desejado
        if video_file.suffix.lower() == f'.{args.format}':
            logger.info(f"[{i}/{len(video_files)}] Pulando (já é {args.format.upper()}): {video_file.name}")
            continue
        
        # Pular se o arquivo de saída já existe
        if output_file.exists():
            logger.warning(f"[{i}/{len(video_files)}] Pulando ({args.format.upper()} já existe): {output_file.name}")
            continue
        
        logger.info(f"[{i}/{len(video_files)}]")
        if args.format == 'mp4':
            if convert_to_mp4(video_file, output_file, args.codec, args.preset, args.quality):
                converted += 1
            else:
                failed += 1
        else:
            if convert_to_mp3(video_file, output_file):
                converted += 1
            else:
                failed += 1
    
    logger.info("-" * 60)
    logger.info(f"Resumo: {converted} convertido(s), {failed} falha(s)")
    
    sys.exit(0 if failed == 0 else 1)


if __name__ == '__main__':
    main()
