"""Инструмент запроса к внешнему REST API на примере погоды в городах офисов."""

from typing import Any

import requests
from mcp.server.mcpserver.exceptions import ToolError

from app.config import WEATHER_API_URL, WEATHER_TIMEOUT_SECONDS
from database.connection import connect

# Коды состояния погоды Open-Meteo и их расшифровка.
WEATHER_CONDITIONS = {
    0: "ясно",
    1: "преимущественно ясно",
    2: "переменная облачность",
    3: "пасмурно",
    45: "туман",
    48: "изморозь",
    51: "лёгкая морось",
    53: "морось",
    55: "сильная морось",
    61: "небольшой дождь",
    63: "дождь",
    65: "сильный дождь",
    66: "ледяной дождь",
    67: "сильный ледяной дождь",
    71: "небольшой снег",
    73: "снег",
    75: "сильный снег",
    77: "снежные зёрна",
    80: "небольшой ливень",
    81: "ливень",
    82: "сильный ливень",
    85: "небольшой снегопад",
    86: "сильный снегопад",
    95: "гроза",
    96: "гроза с небольшим градом",
    99: "гроза с сильным градом",
}


def _find_office(city: str) -> dict[str, Any]:
    """Найти офис компании по названию города без учёта регистра."""
    connection = connect()
    try:
        rows = connection.execute("SELECT city, address, latitude, longitude FROM offices").fetchall()
    finally:
        connection.close()
    wanted = city.strip().casefold()
    for row in rows:
        if row["city"].casefold() == wanted:
            return dict(row)
    available = ", ".join(row["city"] for row in rows)
    raise ToolError(f"В городе «{city}» нет офиса компании. Офисы есть в городах: {available}.")


def get_office_weather(city: str) -> dict[str, Any]:
    """Узнать текущую погоду в городе, где находится офис компании.

    Используйте, когда сотруднику нужна погода для планирования выезда или
    работы на улице. Город должен быть городом одного из офисов компании.

    Args:
        city: Название города, например "Санкт-Петербург".

    Returns:
        Словарь с городом, адресом офиса, временем замера, температурой в градусах
        Цельсия, скоростью ветра в км/ч и описанием погоды.
    """
    office = _find_office(city)
    params = {
        "latitude": office["latitude"],
        "longitude": office["longitude"],
        "current": "temperature_2m,wind_speed_10m,weather_code",
        "timezone": "auto",
    }
    try:
        response = requests.get(WEATHER_API_URL, params=params, timeout=WEATHER_TIMEOUT_SECONDS)
    except requests.RequestException as exc:
        raise ToolError(f"Сервис погоды недоступен: {exc}") from exc
    if response.status_code != 200:
        raise ToolError(
            f"Сервис погоды вернул код состояния {response.status_code} вместо 200."
        )
    current = response.json().get("current", {})

    return {
        "city": office["city"],
        "office_address": office["address"],
        "measured_at": current.get("time"),
        "temperature_c": current.get("temperature_2m"),
        "wind_speed_kmh": current.get("wind_speed_10m"),
        "condition": WEATHER_CONDITIONS.get(current.get("weather_code"), "неизвестно"),
    }
