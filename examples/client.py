"""Пример MCP-клиента: подключается к серверу и вызывает каждый инструмент.

Запуск из корня проекта:
    python examples/client.py

Клиент запускает сервер командой «python -m app.main» как отдельный процесс
и общается с ним по транспорту stdio.
"""

import asyncio
import json
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def show(title: str, value: object) -> None:
    print(f"\n=== {title} ===")
    print(json.dumps(value, ensure_ascii=False, indent=2, default=str))


async def main() -> None:
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.main"],
        cwd=str(PROJECT_ROOT),
    )
    async with Client(server) as client:
        show("Подключение установлено", client.server_info)
        tools = await client.list_tools()
        show(
            "Инструменты сервера",
            [
                {"name": tool.name, "description": tool.description}
                for tool in tools.tools
            ],
        )

        calls = [
            ("Поиск по документам", "search_documents", {"query": "отпуск согласование"}),
            ("Чтение документа", "read_document", {"filename": "03-politika-otpuskov.md"}),
            ("Поиск сотрудников", "search_employees", {"query": "инженер"}),
            ("Карточка сотрудника", "get_employee", {"employee_id": 1}),
            ("Погода в городе офиса", "get_office_weather", {"city": "Санкт-Петербург"}),
            ("Ошибка: документ не найден", "read_document", {"filename": "no-such-file.md"}),
        ]
        for title, name, arguments in calls:
            result = await client.call_tool(name, arguments)
            data = result.structured_content
            if data is None:
                data = [block.text for block in result.content]
            show(title, {"error": result.is_error, "result": data})


if __name__ == "__main__":
    asyncio.run(main())
