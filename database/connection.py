"""Открытие базы данных справочника для инструментов сервера."""

import sqlite3

from app.config import DB_PATH


def connect() -> sqlite3.Connection:
    """Открыть базу данных и подготовить её для чтения инструментами.

    Строки результата возвращаются как объекты, к полям которых обращаются по имени.
    В SQLite добавляется функция casefold: встроенный LIKE не учитывает регистр
    только для латинских букв, а для русских имён и должностей регистр нужно
    сравнивать функцией casefold из Python.
    """
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.create_function("casefold", 1, lambda value: (value or "").casefold())
    return connection
