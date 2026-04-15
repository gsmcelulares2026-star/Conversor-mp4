# Setup Manual do Ambiente

Se preferir configurar manualmente, siga os passos abaixo:

## 1. Ativar Ambiente Virtual

### Windows (PowerShell):
```powershell
venv\Scripts\Activate.ps1
```

### Windows (CMD):
```cmd
venv\Scripts\activate.bat
```

### macOS/Linux:
```bash
source venv/bin/activate
```

## 2. Instalar Dependências (opcional)

```bash
pip install -r requirements.txt
```

*Nota: O requirements.txt está vazio pois não usamos dependências externas*

## 3. Executar o Script

```bash
python converter.py
```

## 4. Desativar Ambiente Virtual

```bash
deactivate
```

---

## Verificação de Ambiente

Para verificar se o ambiente está ativado corretamente:

```bash
# Deve mostrar o caminho do venv
python -c "import sys; print(sys.prefix)"

# Deve estar no venv/Scripts/python.exe (Windows) ou venv/bin/python (Unix)
which python

# Ou verificar o FFmpeg
ffmpeg -version
```

Se tudo estiver correto, você pode executar `python converter.py`
