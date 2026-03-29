# Python Migrated

Projeto Python equivalente ao legado Java.

## Stack
- Python 3.11+
- FastAPI
- Uvicorn
- Pytest
- SQLAlchemy (estrutura preparada)

## Como abrir no PyCharm
1. File > Open
2. Selecione a pasta `python-migrated`
3. Crie um interpreter `Project venv`
4. Abra o terminal do PyCharm
5. Rode `pip install -r requirements.txt`

## Como executar
```bash
uvicorn src.app.main:app --reload
```

## Como testar
```bash
pytest
```
