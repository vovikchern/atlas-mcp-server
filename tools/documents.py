"""Инструменты доступа к базе знаний — документам компании в файлах Markdown.

Важно: инструменты ничего не печатают в stdout. Для сервера с транспортом stdio
stdout — это канал связи с клиентом, и лишний текст в нём ломает протокол.
"""

import re
from pathlib import Path
from typing import Any

from mcp.server.mcpserver.exceptions import ToolError

from app.config import DOCS_DIR

ALLOWED_SUFFIXES = {".md", ".txt"}
MAX_SNIPPETS = 3


def _resolve(filename: str) -> Path:
    """Найти файл документа и убедиться, что к нему разрешено обращаться."""
    docs_root = DOCS_DIR.resolve()
    path = (docs_root / filename).resolve()
    if not path.is_relative_to(docs_root) or path.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ToolError(
            f"Файл «{filename}» недоступен: читать можно только документы из базы знаний."
        )
    if not path.is_file():
        raise ToolError(
            f"Документ «{filename}» не найден. Имена файлов возвращает поиск по документам."
        )
    return path


def _split_query(query: str) -> list[str]:
    """Разбить запрос на слова без учёта регистра."""
    return [word for word in re.split(r"\s+", query.strip().casefold()) if word]


def search_documents(query: str, max_results: int = 5) -> dict[str, Any]:
    """Найти документы базы знаний компании по словам запроса.

    Подходит для вопросов о правилах, сроках и порядке работы. Документ считается
    найденным, если в нём есть хотя бы одно слово запроса. Чем больше слов
    совпало, тем выше документ в списке.

    Args:
        query: Слова для поиска, например "отпуск согласование".
        max_results: Сколько документов вернуть, не более 20.

    Returns:
        Словарь с запросом, числом найденных документов и списком результатов.
        В каждом результате имя файла, название документа, совпавшие слова
        и строки документа, где они встретились.
    """
    words = _split_query(query)
    if not words:
        raise ToolError("Запрос пустой: укажите хотя бы одно слово.")
    max_results = max(1, min(int(max_results), 20))

    results = []
    for path in sorted(DOCS_DIR.iterdir()):
        if path.suffix.lower() not in ALLOWED_SUFFIXES or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        text_lower = text.casefold()
        matched = [word for word in words if word in text_lower]
        if not matched:
            continue
        snippets = [
            {"line": number, "text": line.strip()[:300]}
            for number, line in enumerate(text.splitlines(), start=1)
            if line.strip() and any(word in line.casefold() for word in matched)
        ]
        results.append(
            {
                "filename": path.name,
                "title": text.splitlines()[0].lstrip("# ").strip(),
                "matched_words": matched,
                "snippets": snippets[:MAX_SNIPPETS],
            }
        )
    # Сначала документы, где совпало больше слов; при равенстве — по имени файла.
    results.sort(key=lambda item: -len(item["matched_words"]))
    return {"query": query, "total": len(results), "results": results[:max_results]}


def read_document(filename: str) -> str:
    """Прочитать полный текст одного документа базы знаний.

    Используйте после поиска по документам, чтобы узнать подробности.

    Args:
        filename: Имя файла документа, например "03-politika-otpuskov.md".

    Returns:
        Полный текст документа.
    """
    return _resolve(filename).read_text(encoding="utf-8")
