"""Точка входа: создаёт MCP-сервер и запускает его.

Запуск из корня проекта:
    python -m app.main

По умолчанию используется транспорт stdio: клиент сам запускает эту команду
как отдельный процесс и общается с ней через стандартные потоки ввода и вывода.

Вариант --transport streamable-http поднимает сервер как веб-сервис по адресу
http://127.0.0.1:8000/mcp. Вариант --transport sse — по адресу
http://127.0.0.1:8000/sse; этот транспорт нужен, например, узлу «MCP Client Tool»
в n8n. Чтобы к серверу можно было обращаться с других компьютеров или из
контейнера Docker, укажите --host 0.0.0.0.
"""

import argparse

from server.mcp_server import create_server


def main() -> None:
    parser = argparse.ArgumentParser(description="MCP-сервер данных компании «Атлас»")
    parser.add_argument(
        "--transport",
        choices=("stdio", "streamable-http", "sse"),
        default="stdio",
        help="Способ связи с клиентом (по умолчанию stdio)",
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="Адрес для сетевых транспортов streamable-http и sse (по умолчанию 127.0.0.1 — только этот компьютер)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Порт для сетевых транспортов streamable-http и sse (по умолчанию 8000)",
    )
    args = parser.parse_args()

    server = create_server()
    if args.transport == "stdio":
        server.run(transport="stdio")
    else:
        server.run(transport=args.transport, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
