# Yatube API

## Локальный запуск

Из каталога DRF/yatube:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe manage.py migrate
    .\.venv\Scripts\python.exe manage.py seed_demo
    .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000

API доступен по адресу http://127.0.0.1:8000/api/v1/posts/.

## Запуск в Docker

Из каталога DRF/yatube:

    Copy-Item .env.example .env
    docker compose -f docker-compose.production.yml up -d --build

Адрес и порт задаются переменными в .env.
