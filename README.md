# 🎬 Video Converter - MP4 & MP3

Conversor profissional de vídeos para MP4 e extrator de áudio para MP3. Suporta múltiplos formatos e oferece controle fino sobre qualidade e velocidade de conversão.

## ✨ Características

- ✅ **Interface Web Moderna** - Design responsivo e intuitivo com tema escuro
- ✅ **Conversão para MP4** - Vídeos de alta qualidade com codec H.264
- ✅ **Extração para MP3** - Áudio de alta qualidade com bitrate configurável
- ✅ **Suporte a Múltiplos Formatos** - MKV, AVI, MOV, FLV, WEBM, WMV, M4V, 3GP, TS, MTS, MP4
- ✅ **API REST** - Flask API para integração programática
- ✅ **Controle de Qualidade** - Ajuste CRF (0-51) para vídeo e bitrate para áudio
- ✅ **Velocidade de Conversão** - 9 presets (ultrafast a veryslow)
- ✅ **Processamento em Background** - Conversões não bloqueantes
- ✅ **Gerenciamento de Arquivos** - Upload, download e delete
- ✅ **Logging Detalhado** - Rastreamento completo do progresso
- ✅ **Sem Dependências Python Externas** - CLI usa apenas subprocess

## 📁 Estrutura do Projeto

```
converter/
├── src/                      # Código-fonte Python
│   ├── converter.py         # Script CLI para conversões
│   └── api.py               # API REST Flask
├── web/                     # Interface Web
│   ├── index.html           # Página principal
│   ├── style.css            # Estilos modernos
│   └── script.js            # Lógica JavaScript
├── input/                   # Pasta para vídeos de entrada
├── output/                  # Pasta para vídeos convertidos
├── requirements.txt         # Dependências Python
├── README.md                # Este arquivo
├── QUICKSTART.md            # Guia de início rápido
└── run.bat / run.sh         # Scripts para rodar a API
```

## 🚀 Início Rápido

### 1️⃣ Instalar FFmpeg

#### Windows (PowerShell como Admin)
```powershell
# Opção 1: Chocolatey
choco install ffmpeg

# Opção 2: Winget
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

#### Verificar instalação
```bash
ffmpeg -version
```

### 2️⃣ Configurar Ambiente Python

#### Windows
```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente
.\venv\Scripts\Activate.ps1

# Instalar dependências
pip install -r requirements.txt
```

#### macOS/Linux
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 3️⃣ Usar a Interface Web

```bash
# Ativar o ambiente virtual
# Windows: .\venv\Scripts\Activate.ps1
# macOS/Linux: source venv/bin/activate

# Rodar a API
python src/api.py

# Abrir no navegador
# http://127.0.0.1:5000
```

### 4️⃣ Usar CLI (Linha de Comando)

```bash
# Converter um arquivo específico
python src/converter.py -f video.mkv

# Converter todos os vídeos do diretório
python src/converter.py -d ./input

# Com opções customizadas
python src/converter.py -d ./input -p fast -q 28

# Mostrar ajuda
python src/converter.py -h
```

## 📖 Guia Completo

### Interface Web

A interface web pode ser acessada em `http://127.0.0.1:5000` após iniciar a API.

#### Recursos:
- 📤 **Upload Drag & Drop** - Arraste arquivos ou clique para selecionar
- ⚙️ **Configurações** - Ajuste preset, qualidade e formato (MP4/MP3) dinamicamente
- 📁 **Gerenciador de Arquivos** - Visualize, converta, delete e baixe vídeos e áudios
- 🔄 **Atualização Automática** - Lista se atualiza a cada 5 segundos
- 🔴 **Status do Sistema** - Verifica disponibilidade do FFmpeg

#### Presets de Velocidade

| Preset | Velocidade | Qualidade | Uso |
|--------|-----------|-----------|-----|
| ultrafast | Muito Rápida | Baixa | Testes, streams live |
| superfast | Super Rápida | Baixa | Processamento rápido |
| veryfast | Muito Rápida | Média | Conversão rápida |
| faster | Mais Rápida | Média-Alta | Conversão balanceada |
| fast | Rápida | Boa | Recomendado para maioria |
| **medium** | Normal | Ótima | **RECOMENDADO** |
| slow | Lenta | Excelente | Alta qualidade |
| slower | Muito Lenta | Excelente | Máxima qualidade |
| veryslow | Extremamente Lenta | Máxima | Arquivo final pequeno |

#### CRF (Quality)

- **0**: Qualidade lossless (arquivo muito grande)
- **23** ⭐: Recomendado (ótima qualidade, bom tamanho)
- **28**: Qualidade visível (arquivo menor)
- **51**: Pior qualidade (arquivo muito pequeno)

**Regra Geral**: +6 em CRF ≈ 50% do tamanho anterior com qualidade aceitável

### CLI - Linha de Comando

#### Converter um arquivo específico
```bash
python src/converter.py -f meu_video.mkv
```

#### Converter pasta inteira
```bash
python src/converter.py -d ./input
python src/converter.py -d /caminho/para/videos
```

#### Opções de Qualidade
```bash
# Conversão rápida (menor qualidade)
python src/converter.py -d ./input -p fast -q 28

# Conversão padrão (recomendado)
python src/converter.py -d ./input -p medium -q 23

# Conversão lenta (alta qualidade)
python src/converter.py -d ./input -p slow -q 20

# Extrair áudio MP3
python src/converter.py -d ./input --format mp3
```

#### Todos os argumentos
```
-d, --directory DIR       Diretório com vídeos (padrão: .)
-f, --file FILE          Arquivo específico para converter
-p, --preset PRESET      Velocidade (padrão: medium)
-q, --quality CRF        Qualidade 0-51, menor = melhor (padrão: 23)
--format FORMAT          Formato de saída mp4 ou mp3 (padrão: mp4)
-c, --codec CODEC        Codec de vídeo (padrão: libx264)
```

### Obter ajuda:
```bash
python src/converter.py --help
```

## 🛠️ Requisitos

### Requisitos do Sistema

- **Python 3.6+**
- **FFmpeg** instalado e no PATH
- **2GB+ RAM** para processamento
- **Espaço em disco** suficiente (2x o tamanho dos vídeos)

### Dependências Python

```
flask==2.3.0
flask-cors==4.0.0
```

Ver [requirements.txt](requirements.txt) para versões exatas.

### API REST - Endpoints

**GET /api/videos**
- Lista todos os vídeos (entrada e saída)
- Retorna metadados, tamanho, data de criação

**POST /api/convert**
```json
{
  "filename": "video.mkv",
  "preset": "medium",
  "quality": 23,
  "format": "mp4"
}
```
Parâmetros opcionais: `format` ("mp4" ou "mp3", padrão: "mp4")

**GET /api/download/<filename>**
- Baixa um vídeo convertido

**DELETE /api/delete/<type>/<filename>**
- `type`: "input" ou "output"
- Deleta arquivo permanentemente

**GET /api/status**
- Verifica status do sistema
- Verifica disponibilidade do FFmpeg
- Retorna contagem de arquivos

## 📊 Comparação de Codecs

| Codec | Qualidade | Compatibilidade | Velocidade |
|-------|-----------|-----------------|-----------|
| libx264 ⭐ | Excelente | Máxima | Rápida |
| libx265 | Melhor (HEVC) | Limitada | Mais lenta |
| mpeg4 | Boa | Máxima | Muito rápida |

## 🐛 Troubleshooting

### "FFmpeg não encontrado"
```bash
# Verificar instalação
ffmpeg -version

# Se não funcionar, reinstale FFmpeg e adicione ao PATH
```

### "Erro de permissão"
```bash
# Windows: Rodar PowerShell como Admin
# Linux/Mac: Usar 'chmod +x' nos scripts
chmod +x run.sh
```

### "Arquivo corrompido após conversão"
- Aumentar CRF (diminuir qualidade): `-q 25`
- Usar preset mais lento: `-p slower`
- Verificar espaço em disco

### Conversão muito lenta
- Use preset mais rápido: `-p fast`
- Diminua a qualidade: `-q 28`
- Reduza resolução (editar converter.py)

## 💡 Dicas e Truques

### 1. Conversão em Lote Otimizada
```bash
# Para múltiplos vídeos, use preset 'fast' para ganho de tempo
python src/converter.py -d ./input -p fast -q 25
```

### 2. Extrair Áudio
Modifique converter.py para adicionar:
```python
# Adicione após criar o comando
cmd.extend(['-vn', '-acodec', 'libmp3lame', '-b:a', '192k'])
```

### 3. Redimensionar Vídeo
```python
# No conversor, adicione:
cmd.extend(['-vf', 'scale=1280:720'])
```

### 4. Batch Processing via API
```python
import requests
import os

for file in os.listdir('input/'):
    requests.post('http://127.0.0.1:5000/api/convert', json={
        'filename': file,
        'preset': 'medium',
        'quality': 23
    })
```

## 📝 Logging

Os logs mostram:
- Status de cada conversão
- Erros e avisos
- Tempo de processamento
- Resumo final

Exemplo:
```
2024-01-15 10:30:45 - INFO - FFmpeg encontrado ✓
2024-01-15 10:30:46 - INFO - Encontrados 3 arquivo(s) de vídeo
2024-01-15 10:30:47 - INFO - Iniciando conversão: video1.mkv
2024-01-15 10:31:30 - INFO - ✓ Convertido com sucesso: video1.mp4
```

## 📈 Performance

Velocidades aproximadas (em 1080p, i7):
- **ultrafast**: 300-400 fps
- **fast**: 50-80 fps  
- **medium**: 30-50 fps
- **slow**: 10-20 fps

Adapte `preset` e `quality` conforme necessário.

## 🔐 Segurança

- Valide extensões de arquivo na web
- Limite tamanho máximo de upload (5GB padrão)
- Use HTTPS em produção
- Autentique acesso à API (adicionar em produção)

## 🤝 Contribuições

Para melhorias:
1. Crie uma branch para sua feature
2. Commit com mensagens descritivas
3. Push para a branch
4. Abra um Pull Request

## 📄 Licença

MIT License - veja LICENSE para detalhes

## 📞 Suporte

Para problemas:
1. Verificar se FFmpeg está instalado
2. Verificar espaço em disco
3. Consultar logs (converter.py mostra tudo)
4. Aumentar CRF/usar preset diferente

## 🎯 Roadmap Futuro

- [ ] Suporte a legendas
- [ ] Redimensionamento automático
- [ ] Fila de prioridades
- [ ] Histórico de conversões
- [ ] Presets de perfil
- [ ] Backup automático
- [ ] Autenticação web
- [ ] Compressão avançada

---

**Desenvolvido em 2024** ⚡
Converta seus vídeos com facilidade e qualidade!
