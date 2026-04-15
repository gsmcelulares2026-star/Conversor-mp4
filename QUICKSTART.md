# 🚀 Começar Aqui / Quick Start

**Tempo estimado: 2 minutos**

## ⚡ Setup Rápido (Primeira Vez)

### 1️⃣ Instalar FFmpeg

**Windows (PowerShell como Admin):**
```powershell
choco install ffmpeg
# ou
winget install FFmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

**Linux (Fedora/RHEL):**
```bash
sudo dnf install ffmpeg
```

### 2️⃣ Verificar Instalação
```bash
ffmpeg -version
python --version
```

---

## 🌐 Interface Web (Recomendado!)

### Windows
```powershell
# Simplesmente clique em: run.bat
# Ou execute:
.\run.bat
```

### macOS/Linux
```bash
chmod +x run.sh
./run.sh
```

### Resultado
```
[*] Iniciando API REST...
===============================================
    Acesse: http://127.0.0.1:5000/
    Pressione Ctrl+C para parar
===============================================
```

**Abra o navegador em:** `http://127.0.0.1:5000/`

### Usar a Interface
1. 📤 **Upload** - Arraste ou clique para enviar vídeos
2. ⚙️ **Configurar** - Escolha qualidade (23 recomendado)
3. 🚀 **Converter** - Clique no botão de conversão
4. ⬇️ **Download** - Baixe o MP4 convertido

---

## 💻 CLI - Linha de Comando

### 1. Preparar Vídeos
```bash
# Coloque seus vídeos na pasta: input/
# Exemplos:
#   input/video1.mkv
#   input/video2.avi
#   input/video3.mov
```

### 2. Windows
```powershell
# Ativar ambiente
.\venv\Scripts\Activate.ps1

# Converter
python src/converter.py -d ./input

# Resultado → output/
```

### 3. macOS/Linux
```bash
# Ativar ambiente
source venv/bin/activate

# Converter
python src/converter.py -d ./input

# Resultado → output/
```

### Opções Rápidas
```bash
# Padrão (recomendado)
python src/converter.py -d ./input

# Conversão rápida (menor tamanho)
python src/converter.py -d ./input -p fast -q 28

# Qualidade máxima (arquivo grande)
python src/converter.py -d ./input -p slow -q 20

# Um arquivo apenas
python src/converter.py -f video.mkv
```

---

## 📁 Estrutura de Pastas

```
Seu Projeto/
├── input/      ← Coloque seus vídeos aqui
├── output/     ← Vídeos convertidos aqui
├── src/
│   ├── converter.py   (CLI)
│   └── api.py         (Web)
├── web/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── run.bat / run.sh   (Iniciar API)
```

---

## ⚙️ Presets Rápidos

| Preset | Velocidade | Para |
|--------|-----------|------|
| ultra fast | 🚀🚀🚀 Rápido | Testes |
| **fast** | 🚀 Rápido | **Recomendado** |
| medium | 🟡 Normal | Padrão |
| slow | 🐢 Lento | Qualidade |

---

## 🎯 Exemplos Rápidos

### Exemplo 1: Um arquivo MKV para MP4
```bash
python src/converter.py -f "Meu Video.mkv"
# Resultado: Meu Video.mp4
```

### Exemplo 2: Converter pasta inteira
```bash
# Colocar arquivos em input/
python src/converter.py -d ./input
# Resultado: Todos em output/
```

### Exemplo 3: Conversão personalizada
```bash
# Qualidade 25, preset fast
python src/converter.py -d ./input -p fast -q 25
```

---

## 🆘 Troubleshooting Rápido

### Problema: "FFmpeg não encontrado"
**Solução:**
```bash
# Verificar se FFmpeg está no PATH
ffmpeg -version

# Se mostrar erro, reinstale FFmpeg
# Windows: choco install ffmpeg
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg
```

### Problema: Porta 5000 em uso
**Solução:**
1. Editar `src/api.py` última linha
2. Mudar `port=5000` para `port=5001`
3. Abrir `http://127.0.0.1:5001`

### Problema: Conversão muito lenta  
**Solução:**
```bash
# Use preset "fast"
python src/converter.py -d ./input -p fast
# Ou aumente o CRF (diminui qualidade)
python src/converter.py -d ./input -q 28
```

### Problema: Sem espaço em disco
Você precisa de ~2x o tamanho do vídeo original.
Exemplo: 5GB de vídeo = 10GB necessários

---

## 📚 Próximos Passos

- ✅ **Primeiro uso:** Segui este guia
- 📖 **Saber mais:** Ler `README.md`
- ⚙️ **Setup manual:** Ver `SETUP_MANUAL.md`
- 📋 **Índice:** Ver `INDEX.md`

---

**Sucesso!** 🎉
Se tiver dúvidas, consulteprogramadore `README.md` ou `SETUP_MANUAL.md`

## 📝 Exemplos de Uso

### Converter todos os vídeos (recomendado para primeira vez):
```bash
python converter.py
# ou
./run.bat          # Windows
./run.sh           # macOS/Linux
```

### Converter com qualidade rápida:
```bash
python converter.py -p fast -q 25
```

### Converter um arquivo específico:
```bash
python converter.py -f "nome_do_arquivo.mkv"
```

### Ver todas as opções:
```bash
python converter.py --help
```

---

## 📊 Tempos Aproximados de Conversão

Para um vídeo de 1 hora em 1920x1080:
- **fast + q28**: ~10-15 minutos
- **medium + q23**: ~30-45 minutos (recomendado)
- **slow + q18**: ~60-90 minutos

*Tempo varia com CPU e codec*

---

## 🆘 Problemas Comuns

| Problema | Solução |
|----------|---------|
| "ffmpeg: command not found" | Instalar FFmpeg ou adicionar ao PATH |
| Arquivo não encontrado | Verificar o caminho e nome do arquivo |
| Espaço em disco insuficiente | Liberar espaço (arquivo MP4 ≈ tamanho do original) |
| Conversão muito lenta | Use: `python converter.py -p fast -q 28` |

---

## 💡 Dicas

✅ **Recomendado:** Deixe rodando à noite para converter muitos vídeos

✅ **Qualidade:** Use `-q 20` para alta qualidade (mais lento)

✅ **Velocidade:** Use `-p fast` para conversão rápida (menos qualidade)

✅ **H.265:** Use `-c libx265` para melhor compressão (mais lento)

---

## 📁 Estrutura do Projeto

```
Padrões de Projeto - Design Patterns (GoF)/
├── converter.py          ← Script principal
├── requirements.txt      ← Dependências
├── README.md             ← Documentação completa
├── QUICKSTART.md         ← Este arquivo
├── run.bat              ← Atalho Windows
├── run.sh               ← Atalho macOS/Linux
└── venv/                ← Ambiente virtual (criado automaticamente)
```

---

## ℹ️ Mais Informações

Veja [README.md](README.md) para documentação completa com todas as opções e configurações avançadas.
