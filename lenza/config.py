"""Конфигурация сервера.

Приоритет источников (по убыванию):
  1. Переменные окружения: LENZA_TOKEN, LENZA_BASE_URL, LENZA_DOMAIN
  2. config.json в корне проекта (рядом с server.py)

Токен проверяется лениво (`require_token`), а не при импорте: это позволяет
запускать юнит-тесты без реальных учётных данных.
"""

import json
import os

# lenza/config.py -> корень проекта на уровень выше
PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(PACKAGE_DIR)

DEFAULT_BASE_URL = "https://api.lenzaos.com"
DEFAULT_DOMAIN = "thefirstbit"

# Таймаут одного HTTP-запроса, сек
TIMEOUT = int(os.environ.get("LENZA_TIMEOUT", "30"))
# Сколько раз повторить запрос при 429/5xx и сетевых сбоях
RETRIES = int(os.environ.get("LENZA_RETRIES", "3"))
# База задержки экспоненциального backoff, сек
BACKOFF_BASE = float(os.environ.get("LENZA_BACKOFF", "0.5"))


def _load_file_config():
    path = os.path.join(PROJECT_DIR, "config.json")
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        # молчать нельзя: иначе вместо «битый конфиг» пользователь увидит
        # невнятную ошибку авторизации на первом же запросе
        raise RuntimeError(f"config.json повреждён ({path}): {e}") from e
    except OSError as e:
        raise RuntimeError(f"config.json не читается ({path}): {e}") from e
    if not isinstance(data, dict):
        raise RuntimeError(
            f"config.json должен содержать объект, а не {type(data).__name__} ({path})")
    return data


_file_cfg = _load_file_config()

TOKEN = os.environ.get("LENZA_TOKEN") or _file_cfg.get("token", "")
BASE_URL = (os.environ.get("LENZA_BASE_URL")
            or _file_cfg.get("base_url") or DEFAULT_BASE_URL).rstrip("/")
DOMAIN = os.environ.get("LENZA_DOMAIN") or _file_cfg.get("domain") or DEFAULT_DOMAIN


def require_token():
    """Возвращает токен либо падает с понятным сообщением. Вызывается при старте."""
    if not TOKEN:
        raise RuntimeError(
            "Токен не задан. Установите переменную окружения LENZA_TOKEN "
            "или добавьте 'token' в config.json рядом с server.py "
            f"(ожидался путь: {os.path.join(PROJECT_DIR, 'config.json')})."
        )
    return TOKEN
