"""Сборка MCP-сервера: создание сервера и регистрация инструментов.

Здесь перечислены все инструменты проекта. Чтобы добавить новый инструмент,
напишите функцию в папке tools и добавьте её в список TOOLS.
"""

from mcp.server import MCPServer

from tools import (
    get_employee,
    get_office_weather,
    read_document,
    search_documents,
    search_employees,
)

# Подсказка для AI-клиента: ему она объясняет, какие данные доступны и как ими пользоваться.
INSTRUCTIONS = """
Сервер отдаёт данные сервисной компании «Атлас»: базу знаний с внутренними
документами и справочник сотрудников.

- Вопросы о правилах, сроках и порядке работы: найдите документ поиском
  search_documents, затем прочитайте его целиком через read_document.
- Вопросы о сотрудниках, отделах и телефонах: search_employees, а подробности
  о сотруднике — get_employee по его номеру.
- Погода в городе офиса: get_office_weather.

Отвечайте только на основе данных инструментов. Если данных не хватает,
так и скажите.
"""

# Список инструментов сервера. Порядок в нём — порядок в списке инструментов для клиента.
TOOLS = (
    search_documents,
    read_document,
    search_employees,
    get_employee,
    get_office_weather,
)


def create_server() -> MCPServer:
    """Создать MCP-сервер и зарегистрировать на нём все инструменты из TOOLS."""
    server = MCPServer(
        name="atlas-knowledge-server",
        version="1.0.0",
        instructions=INSTRUCTIONS,
    )
    for tool in TOOLS:
        server.add_tool(tool)
    return server
