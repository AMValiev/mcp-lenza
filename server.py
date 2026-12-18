"""MCP-сервер Lenza — точка входа.

Конфиг (приоритет по убыванию):
  1. Переменные окружения: LENZA_TOKEN, LENZA_BASE_URL, LENZA_DOMAIN
  2. config.json рядом с сервером: {"token", "base_url", "domain"}

Реализация разложена по пакету lenza/:
  config      — настройки и токен
  client      — HTTP-слой, retry, ошибки, кэш
  parsing     — нормализация ответов, rich text, упоминания
  app         — экземпляр FastMCP и общие помощники
  tools_read     — инструменты чтения
  tools_write    — инструменты записи
  tools_messages — отдельные сообщения, отложенные, черновики
  tools_chats    — управление чатами и каналами
  tools_files    — загрузка, отправка и скачивание файлов
  tools_threads  — треды и подписки
  tools_polls    — опросы в сообщениях
  tools_work     — проекты и задачи (Work)
"""

import logging
import os
import sys

from lenza import config
from lenza.app import mcp

# Логи в stderr: stdout занят транспортом MCP
logging.basicConfig(
    level=os.environ.get("LENZA_LOG_LEVEL", "WARNING").upper(),
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    stream=sys.stderr,
)

# Импорт регистрирует инструменты через декоратор @mcp.tool()
from lenza import (  # noqa: E402,F401
    tools_chats,
    tools_files,
    tools_messages,
    tools_polls,
    tools_read,
    tools_threads,
    tools_work,
    tools_write,
)

if __name__ == "__main__":
    config.require_token()  # падаем сразу, а не на первом запросе
    mcp.run()
