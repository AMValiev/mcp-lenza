# План аудита и развития MCP-сервера Lenza

## Что проверено

Проект: `mcp-lenza/` — 792 строки, 33 инструмента, один файл. Git чист, `config.json`
не в индексе, токенов в истории нет (в README только заглушка `NKHF_...`).
Сверено с `docs/lenza_api_swagger.yaml` (529 путей) и живым API (read-only).

## Найденные дефекты

### Критичные — инструмент всегда возвращает пустоту

| № | Место | Суть |
|---|---|---|
| 1 | `lenza_get_attachments` | API отдаёт `{"item":[...],"count":N}`, код читает `"items"` → всегда `[]`. Проверено: в чате 49 файлов, инструмент вернул пусто |
| 2 | `lenza_get_pinned_messages` | API отдаёт `{"item":[...]}`, код ждёт список → всегда `[]`. Проверено: 1 закреп, вернул пусто |
| 3 | `lenza_get_activity` | API отдаёт `{"items":[...],...}`, тип `-> list`, распаковки нет → LLM получает dict вместо списка |
| 4 | `lenza_get_chat_links` | API отдаёт `{"item":[...],"count":N}`, тип `-> list`, распаковки нет |

### Rich text и упоминания

| № | Место | Суть |
|---|---|---|
| 5 | `_parse_rich_text` | Offset ссылок считается ДО вырезания HTML → стиль уезжает. Проверено: `<b>жир</b> и [ссылка](url) после` → ссылка легла на слово «после» |
| 6 | `_parse_rich_text` | Docstring и описание инструмента обещают Markdown (`**жирный**`, `` `код` ``, `~~зачёркнуто~~`, `# заголовок`) — не реализовано, только HTML + ссылки. LLM пишет Markdown, он уходит сырым текстом |
| 7 | `_parse_rich_text` | Regex `<(/?[a-zA-Z0-9]+)[^>]*>` съедает `<String>` в `List<String>` → молчаливая потеря текста |
| 8 | `_parse_rich_text` + `_content` | Оба добавляют `MessageParagraph` → в каждом сообщении две одинаковые entity |
| 9 | `_mention_entities` | `text.find()` всегда находит первое вхождение → при двух одинаковых метках оба упоминания указывают на offset 0, второй пользователь не тегается |

### Логика и надёжность

| № | Место | Суть |
|---|---|---|
| 10 | `lenza_reply_message` | Ищет исходное сообщение перебором `/list` (~60 шт). Проверено: `GET /message/{hash}` отдаёт полное сообщение в `{item:{...}}` — комментарий в коде о «пустых полях» неверен. Ответ на старое сообщение сейчас даёт пустую цитату без ошибки |
| 11 | `lenza_get_unread` | `except RuntimeError: continue` глушит любую ошибку (в т.ч. 401) как «нет сообщений» |
| 12 | `_request` | `r.json()` падает на не-JSON теле (502/HTML от прокси) → traceback вместо внятного статуса |
| 13 | `_request` | Если тело — список и статус ≠ 200, `data.get()` даёт `AttributeError` вместо ошибки API |
| 14 | `lenza_search_messages` | `limit` не ограничен: `/search` максимум 50, `/search/chat` — 100. Проверено: `limit=200` → HTTP 400. Также теряется `messages_other` из ответа |
| 15 | `lenza_get_activity` | `/chat/activity` помечен `deprecated: true` в спеке; актуальный — `/activity` |
| 16 | `lenza_reply_in_thread` | Фолбэк при «thread is exists» опирается на совпадение hash сообщения и треда; надёжный путь — `message.thread.hash` |

### Инфраструктура

- Нет тестов, CI, логирования, retry/backoff.
- Зависимости не пришпилены (`mcp>=1.2.0`), тип-хинты `str = None` и голый `list` дают
  неточную JSON-схему инструментов.
- README расходится с фактами (см. п. 6, «нет limit», «`/message/{hash}` пустой»).
- Sidecar `C:\Users\Lenovo\.gemini\...\server.py` идентичен — синхронизировать после правок.

## Ключевая находка для оптимизации

`GET /message?subject_hash&limit&sort=desc&date=<unix_sec>` даёт **настоящую пагинацию с
limit и курсором** (проверено: `limit=5` → 5 сообщений, вторая страница по времени
последнего). Ограничение «`/list` не принимает limit, потолок ~60 сообщений»,
задокументированное как особенность API, обходится полностью. Это меняет
`lenza_get_messages` и открывает выборку истории любой глубины.

---

# План работ

## Этап 1. Реструктуризация в пакет

```
mcp-lenza/
  server.py            точка входа
  lenza/
    __init__.py
    config.py          конфиг, env, валидация
    client.py          _request, retry/backoff, логирование, кламп limit
    parsing.py         rich text, entities, mentions, нормализация ответов
    tools_read.py      инструменты чтения
    tools_write.py     инструменты записи
    tools_files.py     файлы
    tools_admin.py     чаты и участники
  tests/
  pyproject.toml
```

Имена инструментов и сигнатуры сохраняются — существующие вызовы не ломаются.

## Этап 2. Исправление дефектов 1–16

- Единый распаковщик коллекций: `item` / `items` / `created` / список → список (п. 1–4).
- Парсер rich text переписать одним проходом по токенам: сначала строится дерево
  разметки, offset считается по финальному тексту (п. 5, 8). Добавить Markdown
  (`**`, `*`, `` ` ``, ``` ``` ```, `~~`, `#`, `>`) (п. 6). HTML-теги распознавать только
  из белого списка — `List<String>` останется как есть (п. 7).
- Упоминания: поиск метки с позиции предыдущего совпадения (п. 9).
- `lenza_reply_message` → `GET /message/{hash}`, при неудаче — явная ошибка (п. 10).
- `lenza_get_unread`: пропускать только реальные «нет доступа/истории», 401 и сеть
  поднимать наверх (п. 11).
- `_request`: разделить HTTP-ошибку и не-JSON тело, безопасная работа с не-dict (п. 12, 13).
- Кламп `limit` по спеке для search/activity/attachments (п. 14).
- `/chat/activity` → `/activity` (п. 15).
- `lenza_reply_in_thread`: hash треда из `message.thread.hash` (п. 16).

## Этап 3. Оптимизация чтения

- `lenza_get_messages` на `GET /message` с реальным `limit`, `sort`, курсором
  `before_ts` — глубина без ограничения ~60.
- `lenza_get_unread`: батч через `/chat/last_messages` вместо N запросов `/list`
  (сейчас по одному запросу на каждый непрочитанный чат).
- `_slim_message` дополнить: `reactions`, `thread` (hash + число ответов), имена файлов
  вместо только количества, `is_deleted`/`is_cancel`.
- Кэш `/profile` и списка чатов — единый механизм с TTL вместо атрибута функции.

## Этап 4. Новые инструменты

Файлы (закрывает главный пробел для интеграции с 1С ДО):
- `lenza_upload_file` — `GET /file/server/upload?server=MESSAGE_FILE` → загрузка по
  одноразовому URL (проверено: отдаёт `{url, expired_at, limit_size: 3 ГБ}`).
- `lenza_send_file` — загрузка + отправка сообщения с вложением.
- `lenza_download_file` — сохранение файла из чата на диск.

Сообщения:
- `lenza_get_message` — одно сообщение по hash.
- `lenza_pin_message` / `lenza_unpin_message` — `POST/DELETE /message/{hash}/pin`.
- `lenza_schedule_message` / `lenza_get_scheduled` / `lenza_cancel_scheduled` —
  `/message/scheduled`.
- `lenza_get_reactions` — кто и чем отреагировал.
- `lenza_get_message_history` — история правок.

Чаты и участники:
- `lenza_create_chat` — `POST /chat` (group / channel / forum).
- `lenza_add_users` / `lenza_remove_user` / `lenza_leave_chat`.
- `lenza_set_chat_title` / `lenza_set_chat_description`.
- `lenza_archive_chat` / `lenza_get_chat_export`.

Прочее:
- `lenza_get_bookmarks`, `lenza_get_drafts`, `lenza_get_thread_count`.

Итог: 33 → примерно 55 инструментов.

Операции с необратимым эффектом (удаление участника, выход из чата, архивация)
получают явное подтверждение в описании инструмента.

## Этап 5. Тесты и CI

- `pytest`: парсер rich text (все 3 бага как регресс-тесты), mention-offsets,
  нормализация ответов на фикстурах живых payload'ов, кламп limit, обработка ошибок.
- Live smoke-тесты отдельной пометкой, запуск по флагу с реальным токеном.
- GitHub Actions: lint (ruff) + pytest на push и PR.
- Пришпилить версии зависимостей.

## Этап 6. Документация

- README привести в соответствие с фактическим поведением, убрать устаревшие
  «особенности API» (limit у сообщений, пустой `GET /message/{hash}`).
- Раздел про файлы и новые инструменты, таблица покрытия API.
- Синхронизировать sidecar-копию для Gemini CLI.

## Порядок и проверка

Этапы 1–2 → тесты (этап 5, юнит-часть) → 3 → 4 → CI и документация. После каждого
этапа: `pytest`, затем живая проверка read-инструментов; write-инструменты — в тестовом
канале `44fcc093-43d8-4f3c-8959-d1089f6604da`.

Работа в отдельной ветке, коммиты по этапам, в `main` — только после вашей проверки.
Push и PR — по отдельной команде.
