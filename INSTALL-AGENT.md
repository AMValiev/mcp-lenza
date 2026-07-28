# Инструкция для агента: установка MCP-сервера Lenza

Это пошаговая инструкция для AI-агента (Claude Code, OpenCode и др.).
Выполни шаги по порядку, спрашивая пользователя там, где указано.

Источник: https://github.com/AMValiev/mcp-lenza (публичный).
Требования: git, Python ≥ 3.10, PowerShell (для выпуска токена, Windows).

## Шаг 1. Клонирование

Папку установки НЕ спрашивай у пользователя — определи по тому, каким агентом
ты запущен, и клонируй в его папку для MCP:

| Агент | Папка установки |
|---|---|
| Claude Code | `~/.claude/mcp-servers/mcp-lenza` |
| OpenCode | `~/.config/opencode/mcp-servers/mcp-lenza` |
| Gemini CLI | `~/.gemini/config/sidecars/lenza-mcp` |

(`~` = домашняя папка пользователя; на Windows это `C:\Users\<имя>`. Родительские
папки создай, если их нет.)

```bash
git clone https://github.com/AMValiev/mcp-lenza.git "<папка из таблицы>"
cd "<папка из таблицы>"
```

Если репозиторий там уже склонирован — `git pull` вместо клонирования.

## Шаг 2. Зависимости

```bash
python --version        # проверить >= 3.10
pip install -e .
```

## Шаг 3. Токен и config.json

1. Спроси: токен уже есть или выпустить новый?
2. Новый токен — ДВА раздельных вызова (НЕ интерактивный режим, stdin не подсовывать):
   ```powershell
   # а) отправить код на почту:
   powershell -File lenza-get-token.ps1 -Action send -Email user@example.com
   # б) спроси у пользователя код из ПОСЛЕДНЕГО письма и подтверди:
   powershell -File lenza-get-token.ps1 -Action confirm -Email user@example.com -Code 123456
   ```
   Скрипт выведет постоянный токен (`NKHF_...`).
   Если профилей несколько — список выведется, выбор: `-ProfileIndex N` (по умолчанию 0).

   Критично:
   - **Каждый `send` инвалидирует предыдущий код.** Не запускай `send` повторно,
     пока пользователь не сказал, что код не пришёл / не подходит.
   - Код подходит только из ПОСЛЕДНЕГО письма.
   - `incorrect code` → заново `send`, потом `confirm` с НОВЫМ кодом.
   - `please wait` обрабатывается самим скриптом (ждёт и повторяет).

3. Создай `config.json` из шаблона:
   ```bash
   cp config.example.json config.json
   ```
   и впиши токен (`NKHF_...`), при необходимости поправь `domain`.
4. Альтернатива: токен через env `LENZA_TOKEN` — тогда config.json не нужен.

Проверка: `python -c "import requests; r=requests.get('https://api.lenzaos.com/profile', headers={'token':'ТОКЕН'}); print(r.status_code)"` → 200.

## Шаг 4. Регистрация в клиенте

Настрой того клиента, которым ты запущен (тот же, что определил в шаге 1).
Путь к `server.py` — внутри папки установки из шага 1.

### Claude Code

```bash
claude mcp add lenza --scope user -- python "АБСОЛЮТНЫЙ_ПУТЬ\mcp-lenza\server.py"
```

Если CLI недоступен — вручную в `~/.claude.json` → `mcpServers`:

```json
"lenza": {
  "command": "python",
  "args": ["АБСОЛЮТНЫЙ_ПУТЬ\\mcp-lenza\\server.py"]
}
```

### OpenCode

В `opencode.json` (глобальный `~/.config/opencode/opencode.json` или проектный)
добавь в секцию `mcp`:

```json
"lenza": {
  "type": "local",
  "command": ["python", "АБСОЛЮТНЫЙ_ПУТЬ/mcp-lenza/server.py"],
  "enabled": true
}
```

### Gemini CLI

В `~/.gemini/settings.json` → `mcpServers`:

```json
"lenza": {
  "command": "python",
  "args": ["АБСОЛЮТНЫЙ_ПУТЬ\\lenza-mcp\\server.py"]
}
```

Замечания:
- Путь к `server.py` — абсолютный. Для Windows в JSON экранируй `\` или используй `/`.
- Если токен задан через env, добавь `"env": {"LENZA_TOKEN": "..."}` в конфиг
  клиента вместо config.json.

## Шаг 5. Проверка

После перезапуска клиента сервер должен появиться в списке MCP (Claude: `/mcp`;
OpenCode: список инструментов `lenza_*`). Финальный тест — вызвать
`lenza_get_profile`: возвращает hash/login/nickname пользователя = всё работает.

## Типичные проблемы

- **401 при проверке токена** — токен отозван/протух, перевыпусти через `lenza-get-token.ps1`.
- **Сервер не виден после регистрации** — клиент не перезапущен; MCP подхватывается только при старте.
- **`python` не найден на Windows** — попробуй `py` вместо `python` в command клиента.
