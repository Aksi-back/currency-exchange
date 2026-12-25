"""
Конфигурация проекта.

Сюда пишем:
- чтение настроек из окружения / .env
  (хост PostgreSQL, порт, имя БД, пользователь, пароль);
- при желании — host/port приложения, флаги debug.

Не пишем:
- SQL-запросы;
- эндпоинты;
- формулы обмена.

Зачем отдельный файл: пароль и хост БД не хардкодить в dao.
"""
import os
from pathlib import Path

from dotenv import load_dotenv

# путь к .env в корне exchange/ (рядом с main.py)
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

DB_HOST = os.getenv("PG_HOST")
DB_PORT = os.getenv("PG_PORT")
DB_NAME = os.getenv("PG_NAME")
DB_USER = os.getenv("PG_USER")
DB_PASSWORD = os.getenv("PG_PASSWORD")