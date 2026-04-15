# 📋 Video Converter - Índice de Arquivos

## 🎯 Começar Aqui

- **[QUICKSTART.md](QUICKSTART.md)** ⭐ **← A partir daqui!**
  - Setup rápido em 2 minutos
  - Rodar a interface web
  - Exemplos de CLI
  - Troubleshooting básico

## 📚 Documentação Completa

- **[README.md](README.md)**
  - Documentação detalhada completa
  - Interface Web
  - CLI (Linha de Comando)
  - API REST endpoints
  - Dicas de performance
  - Troubleshooting avançado

## 🔧 Instalação Manual

- **[SETUP_MANUAL.md](SETUP_MANUAL.md)**
  - Ativar ambiente virtual manualmente
  - Verificação de ambiente
  - Desativar ambiente
  - Troubleshooting de instalação

## 📁 Estrutura Detalhada do Projeto

```
converter-project/
│
├── 📄 Documentação
│   ├── README.md           📖 Guia completo (comece aqui!)
│   ├── QUICKSTART.md       ⚡ Setup rápido
│   ├── INDEX.md            📋 Este arquivo
│   └── SETUP_MANUAL.md     🔧 Instalação manual
│
├── 🚀 Executáveis
│   ├── run.bat             ▶️  Inicia API (Windows)
│   └── run.sh              ▶️  Inicia API (Linux/macOS)
│
├── 💻 Código-fonte
│   └── src/
│       ├── converter.py    🎬 CLI Script (converter em lote)
│       └── api.py          🌐 API REST (interface web)
│
├── 🎨 Interface Web
│   └── web/
│       ├── index.html      💄 Página principal
│       ├── style.css       🎨 Estilos modernos
│       └── script.js       ⚙️  Lógica JavaScript
│
├── 📁 Diretórios de Mídia
│   ├── input/              📥 Coloque seus vídeos aqui
│   └── output/             📤 Vídeos convertidos aqui
│
├── ⚙️ Configuração
│   ├── requirements.txt     📦 Dependências Python
│   ├── .gitignore          🚫 Arquivos a ignorar no Git
│   └── venv/               🔐 Ambiente virtual
│
└── 🔗 Outro
    └── .git/               💾 Repositório Git
```

## 🔄 Fluxo de Trabalho

### 1. **Primeira Vez (Setup)**
   - Ler: `README.md` → Seção "Início Rápido"
   - Instalar: FFmpeg do seu SO
   - Executar: `run.bat` (Windows) ou `run.sh` (Linux/macOS)

### 2. **Usar a Interface Web**
   - Acessar: `http://127.0.0.1:5000`
   - Upload: Clique ou arraste vídeos
   - Configurar: Qualidade e velocidade
   - Converter: Clique no botão "🚀 Converter"
   - Download: Clique em "⬇️ Download"

### 3. **Usar CLI (Linha de Comando)**
   - Mover vídeos para: `input/`
   - Executar: `python src/converter.py -d ./input`
   - Recuperar: Vídeos em `output/`

### 4. **Gestão de Arquivos**
   - Entrada: `input/` → vídeos originais
   - Saída: `output/` → vídeos convertidos
   - Deletar: Pela interface web ou sistema de arquivos

## 🎯 Guia por Tarefa

### Quero converter um vídeo rapidamente
1. Abrir `QUICKSTART.md`
2. Seguir: "Setup Rápido"
3. Rodar: `run.bat` ou `run.sh`
4. Usar: Interface web em `http://127.0.0.1:5000`

### Quero converter em lote via CLI
1. Colocar vídeos em: `input/`
2. Abrir terminal em: pasta do projeto
3. Executar: `python src/converter.py -d ./input -p fast`
4. Recuperar: Em `output/`

### Quero entender todas as opções
1. Ler: `README.md` completo
2. Seção de interesse:
   - Interface Web → procure "Interface Web"
   - Presets → procure "Presets de Velocidade"
   - API → procure "API REST"
   - Performance → procure "Performance"

### Tenho um erro
1. Verificar: `SETUP_MANUAL.md` → "Verificação de Ambiente"
2. Procurar em: `README.md` → "Troubleshooting"
3. Se ainda não funcionar:
   - Checar se FFmpeg instalado: `ffmpeg -version`
   - Checar Python: `python --version`
   - Espaço em disco disponível: 2x tamanho dos vídeos

## 📞 Suporte Rápido

| Problema | Solução |
|----------|---------|
| FFmpeg não encontrado | Ver README → "FFmpeg não encontrado" |
| Python não encontrado | Instalar Python 3.6+ |
| Porta 5000 em uso | Mudar porta em `src/api.py` linha ~145 |
| Conversão lenta | Aumentar `preset` para "fast" |
| Qualidade baixa | Reduzir `quality` CRF para 20 |

## 🔗 Links Úteis

- FFmpeg: https://ffmpeg.org/
- Python: https://www.python.org/
- Flask: https://flask.palletsprojects.com/

---

**Desenvolvido em 2024** ⚡
Comece lendo `QUICKSTART.md` ou `README.md`!
```

## 🚀 Uso Rápido

### Windows
```cmd
run.bat
```

### macOS/Linux
```bash
./run.sh
```

### Manual (todos OS)
```bash
python converter.py
```

## ⚡ Quick Commands

| Comando | O que faz |
|---------|-----------|
| `python converter.py` | Converte todos os vídeos do diretório |
| `python converter.py -f arquivo.mkv` | Converte um arquivo específico |
| `python converter.py -p fast -q 25` | Conversão rápida com boa qualidade |
| `python converter.py --help` | Mostra todas as opções |
| `python converter.py -d /caminho` | Converte vídeos em outro diretório |

## ✅ Checklist de Setup

- [ ] FFmpeg instalado? (`ffmpeg -version`)
- [ ] Python 3.6+? (`python --version`)
- [ ] Ambiente virtual criado? (`venv/` existe?)
- [ ] Pronto para usar! 🎉

## 📞 Suporte

**Não funciona?** Veja:
1. [QUICKSTART.md - Problemas Comuns](QUICKSTART.md#-problemas-comuns)
2. [README.md - Troubleshooting](README.md#troubleshooting)
3. [Documentação FFmpeg](https://ffmpeg.org/documentation.html)

## 🎬 Próximos Passos

1. **Leia:** [QUICKSTART.md](QUICKSTART.md)
2. **Instale:** FFmpeg em seu sistema
3. **Execute:** Um dos scripts (`run.bat`, `run.sh` ou `converter.py`)
4. **Acompanhe:** Os logs de progresso
5. **Desfrute:** Seus vídeos em MP4! 🎉

---

**Criado em:** 13 de abril de 2026
**Versão:** 1.0
**Status:** Pronto para usar ✅
