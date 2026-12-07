# Kittygram

## Локальный запуск в Docker

Из каталога kittygram:

    Copy-Item .env.example .env
    docker compose up -d --build

Приложение доступно по адресу http://localhost/.

Остановка:

    docker compose down
