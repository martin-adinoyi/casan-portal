# CASAN Portal

The portal is built with FastAPI and managed with `uv`. Deanery and parish
settings are kept in `config.py`.

## Run locally

```powershell
uv sync
uv run uvicorn app:app --reload
```

Open `http://127.0.0.1:8000` in a browser. The open deanery's application page
currently provides a local card preview only. Applications are not sent or
stored; do not enter real personal information yet.

## Run tests

```powershell
uv run python -m pytest
```