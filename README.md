# Video Converter para MP4

Script Python para converter arquivos de vídeo em MP4 usando FFmpeg.

## Características

- ✓ Converte múltiplos formatos de vídeo para MP4 (MKV, AVI, MOV, FLV, WEBM, WMV, etc.)
- ✓ Processa um arquivo ou todos os vídeos de um diretório
- ✓ Configurável: codec, velocidade e qualidade de conversão
- ✓ Logging detalhado do progresso
- ✓ Verifica se FFmpeg está instalado
- ✓ Sem dependências Python externas

## Requisitos

### 1. **FFmpeg instalado no sistema**

#### Windows
- **Opção 1 - Chocolatey:**
  ```bash
  choco install ffmpeg
  ```

- **Opção 2 - Download manual:**
  - Acesse: https://ffmpeg.org/download.html
  - Faça download do executável para Windows
  - Adicione à variável de ambiente PATH

- **Opção 3 - Winget:**
  ```bash
  winget install FFmpeg
  ```

#### macOS
```bash
brew install ffmpeg
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get install ffmpeg
```

#### Linux (Fedora/RHEL)
```bash
sudo dnf install ffmpeg
```

### 2. **Python 3.6+**

Verifique a instalação:
```bash
python --version
ffmpeg -version
```

## Instalação

### 1. Clonar ou preparar o projeto
```bash
cd "Padrões de Projeto - Design Patterns (GoF)"
```

### 2. Criar ambiente virtual
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

*Nota: O requirements.txt está vazio pois usamos apenas bibliotecas padrão do Python*

## Uso

### Uso Básico
Converter todos os vídeos do diretório atual:
```bash
python converter.py
```

### Options Avançadas

#### Converter um arquivo específico:
```bash
python converter.py -f "nome_do_arquivo.mkv"
```

#### Especificar diretório:
```bash
python converter.py -d "C:\caminho\do\diretório"
```

#### Ajustar velocidade de codificação:
```bash
# Rápido (menor qualidade, mais rápido)
python converter.py -p fast

# Lento (melhor qualidade, mais lento)
python converter.py -p slow

# Opções: ultrafast, superfast, veryfast, faster, fast, medium (padrão), slow, slower, veryslow
```

#### Ajustar qualidade (CRF 0-51, menor = melhor):
```bash
# Qualidade alta (mais lento)
python converter.py -q 20

# Qualidade média (padrão)
python converter.py -q 23

# Qualidade menor (mais rápido)
python converter.py -q 28
```

#### Combinar múltiplas opções:
```bash
python converter.py -d "C:\Videos" -p fast -q 25 -c libx265
```

### Obter ajuda:
```bash
python converter.py --help
```

## Exemplo de Saída

```
2026-04-13 10:30:15,123 - INFO - FFmpeg encontrado ✓
2026-04-13 10:30:15,456 - INFO - Encontrados 45 arquivo(s) de vídeo
2026-04-13 10:30:15,456 - INFO - Diretório: C:\Videos\Padrões de Projeto
2026-04-13 10:30:15,456 - INFO - ------------------------------------------------------------
2026-04-13 10:30:15,789 - INFO - [1/45]
2026-04-13 10:30:15,801 - INFO - Iniciando conversão: arquivo1.mkv
2026-04-13 10:33:45,123 - INFO - ✓ Convertido com sucesso: arquivo1.mp4
2026-04-13 10:33:46,456 - INFO - [2/45]
...
2026-04-13 15:45:23,789 - INFO - ------------------------------------------------------------
2026-04-13 15:45:23,790 - INFO - Resumo: 45 convertido(s), 0 falha(s)
```

## Formatos Suportados

**Entrada (entrada):**
- MKV, AVI, MOV, FLV, WEBM, WMV, M4V, 3GP, TS, MTS

**Saída:**
- MP4 (H.264 + AAC)

## Recursos de Configuração

### Codecs de Vídeo Disponíveis
- `libx264` - H.264 (mais compatível)
- `libx265` - H.265 HEVC (melhor compressão)
- `libvpx-vp9` - VP9

### Presets
- **ultrafast/superfast/veryfast/faster/fast** - Conversão rápida, qualidade em tempo real
- **medium** - Padrão, balanço entre velocidade e qualidade
- **slow/slower/veryslow** - Conversão lenta, melhor qualidade

## Dicas de Performance

### Para conversão rápida (sacrificando qualidade):
```bash
python converter.py -p fast -q 28
```

### Para melhor qualidade (sacrificando velocidade):
```bash
python converter.py -p slower -q 18
```

### Para vídeos em tamanho grande (compressão melhor):
```bash
python converter.py -c libx265 -q 23
```

## Troubleshooting

### "FFmpeg não está instalado"
- Verifique se FFmpeg foi instalado corretamente
- Tente adicionar FFmpeg ao PATH do sistema
- Reinicie o terminal após instalar FFmpeg

### "Arquivo não encontrado"
- Verifique o caminho do arquivo
- Use caminho absoluto se necessário

### "Conversão muito lenta"
- Use preset mais rápido: `-p fast`
- Aumente CRF (menor qualidade): `-q 28`

### "Arquivo de saída já existe"
- O script pedirá confirmação antes de sobrescrever

## Notas Importantes

⚠️ **Aviso:**
- A conversão cria um NOVO arquivo MP4, não remove o original
- Verifique se há espaço em disco suficiente (aproximadamente o mesmo tamanho do arquivo original)
- O tempo de conversão varia de acordo com codec, qualidade, velocidade do processador e tamanho do vídeo

💡 **Dica:**
- Rode o script em segundo plano ou durante a noite para conversões em lote

## Licença

Este script é fornecido "tal como está" para uso pessoal.

## Suporte

Para suporte ou problemas, consulte:
- [Documentação FFmpeg](https://ffmpeg.org/documentation.html)
- [Python Subprocess](https://docs.python.org/3/library/subprocess.html)
