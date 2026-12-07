# DRF

В каталоге находятся два Django API: Yatube и учебный Kittygram.

## Подготовка

Из каталога DRF:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Запуск Yatube

    powershell -ExecutionPolicy Bypass -File .\run.ps1 yatube

API доступен по адресу http://127.0.0.1:8000/api/v1/posts/.

## Запуск учебного Kittygram

    powershell -ExecutionPolicy Bypass -File .\run.ps1 kittygram

API доступен по адресу http://127.0.0.1:8001/cats/.
