# House Build Tracker MVP

Учебный проект на FastAPI, SQLAlchemy, Alembic и PostgreSQL для учёта этапов и материалов строительства дома 50 м2.

## Установка и запуск
1. .venv\Scripts\pip install -r requirements.txt
2. copy .env.example .env (указать DATABASE_URL)
3. .venv\Scripts\alembic upgrade head
4. .venv\Scripts\python -m scripts.seed
5. .venv\Scripts\uvicorn app.main:app --reload

Документация API: http://127.0.0

## Запуск автотестов
.venv\Scripts\pytest
