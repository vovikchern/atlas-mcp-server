"""Инструменты доступа к справочнику сотрудников в базе данных SQLite."""

from typing import Any

from mcp.server.mcpserver.exceptions import ToolError

from database.connection import connect

EMPLOYEE_SELECT = """
SELECT e.id, e.full_name, d.name AS department, o.city AS city,
       e.position, e.email, e.work_phone, e.hired_on
FROM employees AS e
JOIN departments AS d ON d.id = e.department_id
JOIN offices AS o ON o.id = e.office_id
"""


def search_employees(query: str) -> dict[str, Any]:
    """Найти сотрудников по фамилии, имени или должности.

    Подходит для вопросов "кто работает в должности", "кто такой сотрудник",
    "кому звонить". Возвращает список с краткими сведениями.

    Args:
        query: Часть имени, фамилии или должности, например "инженер".

    Returns:
        Словарь с запросом и списком сотрудников: номер, ФИО, должность,
        отдел, город, телефон.
    """
    pattern = f"%{query.strip().casefold()}%"
    connection = connect()
    try:
        rows = connection.execute(
            EMPLOYEE_SELECT
            + " WHERE casefold(e.full_name) LIKE ? OR casefold(e.position) LIKE ?"
            + " ORDER BY e.id",
            (pattern, pattern),
        ).fetchall()
    finally:
        connection.close()
    return {
        "query": query,
        "total": len(rows),
        "employees": [
            {
                "id": row["id"],
                "full_name": row["full_name"],
                "position": row["position"],
                "department": row["department"],
                "city": row["city"],
                "work_phone": row["work_phone"],
            }
            for row in rows
        ],
    }


def get_employee(employee_id: int) -> dict[str, Any]:
    """Получить карточку одного сотрудника по его номеру в справочнике.

    Даёт больше сведений, чем поиск: отдел, город, должность, почту, телефон
    и дату приёма на работу. Номер сотрудника возвращает поиск по сотрудникам.

    Args:
        employee_id: Номер сотрудника в справочнике, например 1.

    Returns:
        Словарь со всеми полями карточки сотрудника.
    """
    connection = connect()
    try:
        row = connection.execute(
            EMPLOYEE_SELECT + " WHERE e.id = ?", (int(employee_id),)
        ).fetchone()
    finally:
        connection.close()
    if row is None:
        raise ToolError(f"Сотрудник с номером {employee_id} не найден в справочнике.")
    return dict(row)
