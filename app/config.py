"""Настройки проекта: значения по умолчанию можно переопределить в файле .env.

Файл .env не хранится в репозитории. Его образец — .env.example.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# Корень проекта. Все пути настраиваются относительно него, чтобы сервер
# работал из любой папки: MCP-клиент запускает его, не спрашивая, где мы находимся.
PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

DOCS_DIR = PROJECT_ROOT / os.getenv("DOCS_DIR", "data/documents")
DB_PATH = PROJECT_ROOT / os.getenv("DB_PATH", "database/atlas.db")

WEATHER_API_URL = os.getenv("WEATHER_API_URL", "https://api.open-meteo.com/v1/forecast")
WEATHER_TIMEOUT_SECONDS = float(os.getenv("WEATHER_TIMEOUT_SECONDS", "10"))
