# FastAPI mínimo

API em [FastAPI](https://fastapi.tiangolo.com) pronta para o [Fabroku](https://docs.fabroku.fabricadesoftware.ifc.edu.br). A documentação interativa fica em `/docs`.

| Arquivo | Para quê |
|---|---|
| `requirements.txt` | Dependências; o Fabroku detecta Python por ele |
| `.python-version` | Versão do Python |
| `Procfile` | `web: uvicorn main:app --host 0.0.0.0 --port $PORT` |

O `--port $PORT` é obrigatório: o Fabroku escolhe a porta.

## No Fabroku

**Novo app** → este repositório, branch `main` → **Deploy App**. Não precisa de variável.

## Local

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
