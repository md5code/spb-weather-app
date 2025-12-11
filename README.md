# SPB Weather App

Небольшое веб-приложение на Python (Flask), которое показывает текущую температуру в Санкт-Петербурге и упаковано в Docker-контейнер с встроенным HTTP healthcheck.

## Стек

- Python 3.12
- Flask
- Requests
- Docker (python:3.12-slim)
- Health-check через `HEALTHCHECK` внутри Docker

## Структура проекта

```text
weather-app/
├─ app.py
├─ requirements.txt
└─ Dockerfile
