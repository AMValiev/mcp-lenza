# MCP-сервер Lenza

MCP-сервер для работы с мессенджером [Lenza](https://lenzaos.com): чтение (чаты,
сообщения, поиск, активность) и запись (отправка, rich text, реакции, треды,
quote-reply, упоминания). 33 инструмента.

## Установка

```bash
pip install -r requirements.txt
```

## Конфиг

Приоритет: переменные окружения → `config.json` рядом с `server.py`.

| Параметр | Env | Описание |
|---|---|---|
| `token` | `LENZA_TOKEN` | Постоянный токен API (получить: `lenza-get-token.ps1`, пункт 1) |
| `base_url` | `LENZA_BASE_URL` | По умолчанию `https://api.lenzaos.com` |
| `domain` | `LENZA_DOMAIN` | Домен пространства, нужен для `lenza_get_user` по короткому логину |

`config.json` (шаблон — `config.example.json`, сам файл в `.gitignore`):

```json
{
  "token": "NKHF_...",
  "base_url": "https://api.lenzaos.com",
  "domain": "your-domain"
}
```

## Запуск

```bash
python server.py
```

### Подключение в Claude Code

```json
{
  "mcpServers": {
    "lenza": {
      "command": "python",
      "args": ["/path/to/mcp-lenza/server.py"]
    }
  }
}
```

## Инструменты чтения (21)

| Инструмент | Что возвращает |
|---|---|
| `lenza_get_unread` | Непрочитанные чаты, по N последних сообщений |
| `lenza_get_chats` | Список чатов (фильтр: all/private/group/channel/bot) |
| `lenza_get_chat_info` | Инфо о чате + участники |
| `lenza_get_messages` | Последние N сообщений чата |
| `lenza_get_messages_page` | Листать историю (prev/next/current от якоря) |
| `lenza_search_messages` | Поиск по тексту (глобально или по чату) |
| `lenza_get_activity` | Панель активности: MENTION/THREAD/REACTION/ALL |
| `lenza_get_last_messages_multi` | Последние сообщения по нескольким чатам батчем |
| `lenza_count_messages` | Кол-во сообщений за период |
| `lenza_get_chat_links` | Ссылки, которыми делились в чате |
| `lenza_get_user` | Профиль по login / login@domain / hash |
| `lenza_get_chat_users` | Участники чата |
| `lenza_get_contacts` | Контакты пользователя |
| `lenza_get_common_chats` | Общие чаты с пользователем |
| `lenza_get_online_status` | Последний онлайн (батч) |
| `lenza_get_who_read` | Кто прочитал сообщение |
| `lenza_get_attachments` | Файлы чата |
| `lenza_get_pinned_messages` | Закреплённые сообщения чата |
| `lenza_get_profile` | Твой профиль (для определения «моих» упоминаний) |
| `lenza_get_notices` | Оповещения (ремайндеры) |
| `lenza_get_unread_count` | Счётчик непрочитанных |

## Инструменты записи (12)

| Инструмент | Действие |
|---|---|
| `lenza_send_message` | Отправить сообщение (+ вложения, упоминания, HTML/MD-разметка) |
| `lenza_send_formatted_message` | Rich Text: 11 стилей через `styles` с точным позиционированием |
| `lenza_add_reaction` / `lenza_remove_reaction` | Реакция (эмодзи) на сообщение |
| `lenza_create_thread` | Создать тред по сообщению |
| `lenza_reply_in_thread` | Ответить в треде (создаёт тред, если его нет) |
| `lenza_reply_message` | Ответить на сообщение (quote-reply с цитатой) |
| `lenza_forward_message` | Переслать в другой чат |
| `lenza_mark_read` | Пометить чат прочитанным |
| `lenza_read_mention` | Пометить упоминание прочитанным (снять бейдж «@») |
| `lenza_edit_message` | Редактировать своё сообщение |
| `lenza_cancel_message` | Отменить (удалить) своё сообщение |

## Rich Text (`lenza_send_formatted_message`)

Стили задаются списком `styles`. Позицию лучше передавать через `target`
(подстрока из текста) — `offset`/`length` вычисляются сервером; ручные
`offset`/`length` — fallback.

```json
{
  "chat_hash": "...",
  "text": "Итоги спринта\nЗадача PROJ-123 закрыта.\nСсылка на отчёт\nпервый пункт\nвторой пункт",
  "styles": [
    {"type": "h1", "target": "Итоги спринта"},
    {"type": "code", "target": "PROJ-123"},
    {"type": "link", "target": "Ссылка на отчёт", "url": "https://example.com"},
    {"type": "ordered_list", "target": "первый пункт\nвторой пункт"}
  ]
}
```

Типы: `bold`, `italic`, `underline`, `strikethrough`, `code`, `code_block`
(+`language`), `quote`, `h1`, `link` (+`url`), `unordered_list`, `ordered_list`.

## Упоминания

Сервер не резолвит логины из текста — упоминание работает только через
`user_hash` (берётся из `lenza_get_chat_users` / `lenza_get_user`):

```json
{"chat_hash": "...", "text": "@Имя, посмотри",
 "mentions": [{"user_hash": "<uuid>", "text": "@Имя"}]}
```

`"user_hash": "all"` — упоминание всех в чате.

## Ограничения и особенности

- **Треды: кэш клиента.** Треды, созданные через API, корректно работают на
  бэкенде, но счётчик ответов в клиенте Lenza может не обновиться сразу —
  помогает обновление чата (Ctrl+R) или перезапуск клиента.
- Сообщения отправляются **от имени владельца токена** — отдельной
  бот-идентичности у API нет.
- `/message/{hash}/list` не принимает `limit` — отдаёт ~30–60 сообщений;
  для глубокой истории используй `lenza_get_messages_page`.
- Чаты `bot_assistant` (Lenzabot) не отдают историю (HTTP 500) — пропускаются.

## Типичные сценарии

- **«Проверь непрочитанное»** → `lenza_get_unread` или `lenza_get_activity("MENTION")`
- **«Саммари по каналу X за день»** → `lenza_get_chats` → `lenza_get_messages(hash, 50)`
- **«Саммари по всем каналам»** → `lenza_get_last_messages_multi([hash1, hash2, ...])`
- **«Ответь Арсену»** → `lenza_get_unread` → `lenza_send_message(chat_hash, ...)`
- **«Ответь на это сообщение»** → `lenza_reply_message(chat_hash, message_hash, ...)`
- **«Обсуди в треде»** → `lenza_reply_in_thread(message_hash, ...)`
- **«Поставь реакцию»** → `lenza_add_reaction(message_hash, "👍")`

## Найденные особенности API

Официальная документация API: https://api.lenzaos.com/doc
(локальная копия swagger — `docs/lenza_api_swagger.yaml`).

- `/user` и `/chat/get` возвращают `{created:[...]}`, не плоский массив.
- Пагинация сообщений (`/message/{hash}/prev|next|current`) возвращает `{item:[...]}`.
- `/user/by-login/` ждёт `login@domain`, не короткий логин.
- Текст сообщения — в поле `message` как JSON-строка `{"text","entities","version":2}`;
  отправка тоже требует этот формат (иначе plain text).
- **Реакция ставится `POST /message/{hash}/reaction`** (в спеке только GET/DELETE).
- **Reply-связка** не создаётся полями POST /message — используется тред
  (`POST /chat type=thread message_hash=...`), тред — отдельный чат.
- Типы entity подтверждены снятием эталона с GUI-клиента: зачёркнутый —
  `MessageEntityStrike` (не Strikethrough), ссылка — `MessageEntityTextUrl`
  (не MessageEntityLink).
- Бейдж «@» упоминания снимается отдельным `PUT /message/{hash}/read/mention`.

## Не реализовано (не требовалось)

Создание/удаление групп и каналов, управление участниками, настройки.
