"""Инструменты MCP-сервера. Каждый инструмент — функция с одним чётким назначением.

Новый инструмент добавляется так: напишите функцию в отдельном файле этой папки,
опишите её в строке документации и добавьте в список TOOLS в server/mcp_server.py.
"""

from tools.documents import read_document, search_documents
from tools.employees import get_employee, search_employees
from tools.weather import get_office_weather

__all__ = [
    "search_documents",
    "read_document",
    "search_employees",
    "get_employee",
    "get_office_weather",
]
