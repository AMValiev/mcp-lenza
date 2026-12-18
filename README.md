# MCP-сервер Lenza

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![MCP Specification](https://img.shields.io/badge/MCP-1.0-green.svg)](https://modelcontextprotocol.io)

MCP-сервер для интеграции AI-ассистентов (**Claude Code**, **Antigravity**, **OpenCode**) с корпоративным мессенджером [Lenza](https://lenzaos.com): чтение (чаты, сообщения, поиск, активность), запись (отправка, rich text, реакции, треды, quote-reply, упоминания), опросы, треды, файлы, отложенные сообщения, управление чатами, проекты и задачи (Work). 113 инструментов.

## Установка

### Через AI-агента (Claude Code, Antigravity, OpenCode)

В репозитории есть пошаговая инструкция для агентов — [INSTALL-AGENT.md](INSTALL-AGENT.md).
Достаточно сказать агенту: «установи mcp-lenza по инструкции
https://github.com/AMValiev/mcp-lenza/blob/main/INSTALL-AGENT.md» — он сам
склонирует репозиторий в папку своего клиента, поставит зависимости, выпустит
токен и пропишет сервер в конфиг.

### Вручную

```bash
pip install -e .          # только запуск
pip install -e ".[dev]"   # плюс pytest и ruff
```

Версии зависимостей пришпилены в `pyproject.toml`; `requirements.txt` сведён
к `-e .`, чтобы источник версий был один.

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

### Подключение в AI-клиентах (Claude Code, Antigravity, OpenCode)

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

## Инструменты чтения (23)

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
| `lenza_search_messages_fast` | Быстрый поиск сообщений и тредов (`/search/message-new`) |
| `lenza_get_messages_by_hashes` | Полные сообщения списком по hash (`/messages`) |

`lenza_get_messages` листает историю сам: `limit` не ограничен потолком страницы
API, можно запросить и 500 сообщений. Глубина ограничена только историей чата.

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

Отмена своего сообщения доступна 12 часов, админу и владельцу чата — 72 часа.

## Работа с сообщениями (9)

| Инструмент | Действие |
|---|---|
| `lenza_get_message` | Одно сообщение по hash |
| `lenza_pin_message` / `lenza_unpin_message` | Закрепить / снять закреп |
| `lenza_get_reactions` | Кто и чем отреагировал |
| `lenza_get_message_history` | История правок сообщения |
| `lenza_schedule_message` | Отложить отправку (`send_at` — Unix-время в секундах) |
| `lenza_get_scheduled` | Список отложенных (по чату или все) |
| `lenza_cancel_scheduled` | Отменить отложенное по `scheduled_hash` |
| `lenza_get_drafts` | Черновики |

## Чаты и участники (11)

| Инструмент | Действие |
|---|---|
| `lenza_create_chat` | Создать чат: group / channel / forum_public / forum_private (+ `section_id`, `avatar_hash`) |
| `lenza_add_users` / `lenza_remove_user` | Добавить / исключить участников |
| `lenza_leave_chat` | Покинуть чат/группу от своего имени |
| `lenza_delete_chat` | Полностью удалить канал/группу целиком (для всех участников) |
| `lenza_set_chat_title` / `lenza_set_chat_description` | Переименовать, описание |
| `lenza_archive_chat` | В архив и обратно (`restore=True`) |
| `lenza_get_chat_settings` | Тип, моя роль, кто может писать, видимость истории |
| `lenza_get_chat_export` | Выгрузка переписки за период |
| `lenza_get_thread_count` | Общее число тредов (ручка игнорирует фильтры) |

Необратимые операции — исключение участника, выход из чата, архивация —
помечены в описаниях инструментов, чтобы модель запрашивала подтверждение.

## Файлы (3)

| Инструмент | Действие |
|---|---|
| `lenza_upload_file` | Загрузить файл, получить hash вложения |
| `lenza_send_file` | Загрузка + отправка сообщения с вложением |
| `lenza_download_file` | Сохранить файл из чата на диск |

Предел одного файла — 3 ГБ (отдаётся самим API вместе с URL для загрузки).
Отправить уже загруженный файл можно и через `lenza_send_message`, передав
`attachment_hashes`.

## Треды (5)

| Инструмент | Действие |
|---|---|
| `lenza_get_threads` | Список тредов пользователя (папка «Треды», фильтр `unread`/`mentions`) |
| `lenza_get_unread_threads` | Непрочитанные треды и агрегаты счётчиков |
| `lenza_get_chat_threads` | Список тредов конкретного чата с поиском |
| `lenza_get_thread` | Карточка треда (родитель, настройки, без сообщений) |
| `lenza_subscribe_thread` | Подписаться на тред или отписаться (`subscribe=False`) |

## Опросы (5)

| Инструмент | Действие |
|---|---|
| `lenza_create_poll` | Создать опрос в чате (`regular` или `quiz`, 2–12 вариантов) |
| `lenza_get_poll` | Состояние опроса и варианты ответов по hash сообщения |
| `lenza_vote_poll` | Проголосовать (пустой `option_ids` снимает голос при `allow_revote`) |
| `lenza_close_poll` | Закрыть опрос |
| `lenza_get_poll_voters` | Кто проголосовал за вариант открытого опроса |

## Проекты и задачи — Work (45)

Раздел Work API Lenza: спейсы → проекты → задачи (работы) со статусами-
колонками, исполнителями, наблюдателями, тегами, чек-листами и подзадачами.

Чтение (10):

| Инструмент | Что возвращает |
|---|---|
| `lenza_work_list_spaces` | Спейсы и проекты с колонками статусов (`archive=True` — архивные) |
| `lenza_work_get_project` | Карточка проекта: участники, счётчики |
| `lenza_work_list` | Задачи со всеми фильтрами (статус/приоритет/дедлайн/исполнитель/тег/текст, «мои», архив) |
| `lenza_work_get` | Полная карточка задачи (thread_hash, чек-лист, файлы, теги) |
| `lenza_work_get_by_link` | Карточка по короткой ссылке (short_link) |
| `lenza_work_my` | Мои задачи: todo / done / closed |
| `lenza_work_list_tabs` | Табы (представления) проекта или спейса |
| `lenza_work_events` | Лента событий по задачам (NEW/SNOOZE/DELETE + фильтры) |
| `lenza_work_event_count` | Счётчики событий {new, snooze} |
| `lenza_work_history` | История действий по задаче |

Задачи (21):

| Инструмент | Действие |
|---|---|
| `lenza_work_create` | Создать задачу/подзадачу (status_id обязателен; приоритет, дедлайн, исполнители сразу) |
| `lenza_work_update` | Изменить название/описание |
| `lenza_work_move` | Перенести задачу в другой проект и статус |
| `lenza_work_archive` | Отправить задачу в архив или достать обратно (`restore=True`) |
| `lenza_work_set_time` | Задать интервал дат начала и окончания задачи |
| `lenza_work_add_comment` | Комментарий к задаче (уходит в тред задачи, разметка HTML/MD) |
| `lenza_work_set_status` / `lenza_work_set_priority` / `lenza_work_set_deadline` | Массовая смена атрибутов |
| `lenza_work_set_executors` / `lenza_work_set_followers` | Назначить/снять исполнителей и наблюдателей |
| `lenza_work_set_tags` / `lenza_work_create_tag` / `lenza_work_delete_tag` | Теги задач и проекта |
| `lenza_work_add_checklist` / `lenza_work_update_checklist` / `lenza_work_delete_checklist` | Пункты чек-листа: добавить, изменить текст и исполнителя, удалить |
| `lenza_work_set_checklist_done` | Галочка «выполнено» у пункта |
| `lenza_work_delete` / `lenza_work_restore` | Удалить / восстановить по id |
| `lenza_work_attach_file` | Прикрепить/открепить файл (hash из `lenza_upload_file`) |

Проекты и колонки (13):

| Инструмент | Действие |
|---|---|
| `lenza_work_create_project` / `lenza_work_copy_project` | Создать / копировать проект |
| `lenza_work_add_project_users` / `lenza_work_remove_project_users` | Добавить / исключить участников проекта (роль user/owner) |
| `lenza_work_set_user_access` | Права существующего участника (USER/OWNER/MANAGER/MANAGER_PLUS) — делает проект приватным! |
| `lenza_work_delete_project` | Удалить проект (необратимо) |
| `lenza_work_add_status` / `lenza_work_edit_status` / `lenza_work_delete_status` | Колонки статусов канбана: добавить, переименовать и перекрасить, удалить (порядок на доске сохраняется автоматически) |
| `lenza_work_get_project_fields` / `lenza_work_add_project_field` / `lenza_work_edit_project_field` | Пользовательские (custom) поля проекта: список, создание, редактирование |
| `lenza_work_export_project` | Выгрузка задач проекта в CSV |

События (1): `lenza_work_mark_event` — read/unread/snooze/unsnooze/delete
на событии ленты.

Комментарии к задаче — это автоматически созданный тред (`thread_hash` в
карточке): читать — `lenza_get_messages(chat_hash=thread_hash)`, писать —
`lenza_work_add_comment`.

## Rich Text (`lenza_send_formatted_message`)

Стили задаются списком `styles`. Позицию лучше передавать через `target`
(подстрока из текста) — `offset`/`length` считает сервер MCP по тексту, который
вы передали; ручные `offset`/`length` — fallback, если `target` не найден.
Повторные вхождения одной подстроки берутся по порядку.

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
- Чаты `bot_assistant` (Lenzabot) и чаты с закрытой историей её не отдают —
  пропускаются молча, остальная выборка не страдает.
- Потолки страниц у ручек разные (поиск — 50, поиск по чату — 100, активность —
  100, страница истории — 30). `limit` усекается до потолка, а не отвергается;
  `lenza_get_messages` вместо усечения листает дальше сам.
- Больше 30 сообщений в одну секунду недостижимы при листании вглубь: курсор
  API — время, а не позиция. Такой случай пишется в лог предупреждением.
- Таймаут и повторы настраиваются: `LENZA_TIMEOUT` (30 с), `LENZA_RETRIES` (3),
  `LENZA_BACKOFF` (0.5 с). Повторяются 429 и 5xx, ошибки 4xx — нет.

## Типичные сценарии

- **«Проверь непрочитанное»** → `lenza_get_unread` или `lenza_get_activity("MENTION")`
- **«Саммари по каналу X за день»** → `lenza_get_chats` → `lenza_get_messages(hash, 50)`
- **«Саммари по всем каналам»** → `lenza_get_last_messages_multi([hash1, hash2, ...])`
- **«Ответь Арсену»** → `lenza_get_unread` → `lenza_send_message(chat_hash, ...)`
- **«Ответь на это сообщение»** → `lenza_reply_message(chat_hash, message_hash, ...)`
- **«Обсуди в треде»** → `lenza_reply_in_thread(message_hash, ...)`
- **«Поставь реакцию»** → `lenza_add_reaction(message_hash, "👍")`
- **«Отправь отчёт файлом»** → `lenza_send_file(chat_hash, path, "текст")`
- **«Скачай вложение»** → `lenza_get_attachments` → `lenza_download_file(url, path)`
- **«Напомни в чат утром»** → `lenza_schedule_message(chat_hash, text, send_at)`
- **«Собери рабочую группу»** → `lenza_create_chat` → `lenza_add_users`
- **«Что у меня в задачах»** → `lenza_work_my("todo")` или `lenza_work_event_count`
- **«Список задач проекта»** → `lenza_work_list_spaces` → `lenza_work_list(project_id=...)`
- **«Создай задачу»** → `lenza_work_create(project_id, title, status_id)`
- **«Прокомментируй задачу»** → `lenza_work_add_comment(work_id, text)`

## Найденные особенности API

Официальная документация API: https://api.lenzaos.com/doc
(локальная копия swagger — `docs/lenza_api_swagger.yaml`, синхронизирована
2026-12-18). Эндпоинты, которых в официальной спеке нет или которые описаны в ней
неточно, — в `docs/lenza_api_undocumented.yaml`.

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
- Текст в хранилище экранирован (`&lt;`), а оффсеты разметки посчитаны по
  неэкранированному тексту: клиент сначала раскрывает сущности, потом применяет
  разметку. Без экранирования серверный санитайзер обрезает сообщение по первому `<`.
- Массивы в query передаются через запятую (в спеке `explode: false`). При
  повторении параметра API молча возвращал данные только по последнему значению.
- Вложения, закрепы и ссылки приходят в разных обёртках (`item`, `items`, голый
  список) — нормализуются в одном месте.
- Отложенное сообщение опознаётся полем `id` (инструменты отдают его как
  `scheduled_hash`), поля `hash` у него нет.
- Списка всех реакций нет: `GET /message/{hash}/reaction` требует конкретный
  `name` и отдаёт людей по одному эмодзи.
- `/chat/info` не содержит числа участников; права лежат во вложенном
  `settings`, своя роль — в `role`.
- `lenza_create_chat` возвращает `chat_hash`, а не `hash`. Повторный выход из
  покинутого чата даёт `CHAT_0163 not access`.
- **Work: dot-методы задач** — `work.addWork` (status_id обязателен),
  `work.editWork`, `work.addTag`, `work.delTag`, `work.addChecklist`,
  `work.addProject`, `work.addSpace`. Изначально найдены пробами; после июля 2026
  есть в официальном swagger. Время у задач — секунды Unix (у сообщений —
  микросекунды).
- **Swagger местами указывает не тот HTTP-метод** (проверено 2026-12-18):
  `work.editWork` и `work.saveStatus` описаны как PUT, но сервер принимает
  только POST (на PUT — `OTHER_0002 Not found method`). В спеке
  `work.addCheckList` с заглавной L; сервер принимает оба написания.
- **Work: участники проекта, колонки и чек-листы — методы, снятые с трафика
  веб-клиента** (теперь есть и в официальном swagger; наблюдения о поведении —
  в `docs/lenza_api_undocumented.yaml`):
  `PUT /work.editProject` (`users` — JSON-список, заменяет состав целиком),
  `DELETE /work.deleteProjectUser`, `POST /work.saveStatus` (фиксирует порядок
  колонок; без него новая колонка имеет order=0 и не видна в GUI; при пустом
  `closed` отклоняется с `close is null`, поэтому при отсутствии закрытых
  колонок используется fallback `PUT /work/status`),
  `PUT /work.editStatus` (название и цвет колонки),
  `PUT /work.editCheckListStatus` (галочка у пункта),
  `PUT /work.editCheckList` (текст и исполнитель пункта; снятие исполнителя —
  `user_id=null` вместе с `user_delete=true`), `DELETE /work.delCheckList`.
- Исполнитель пункта чек-листа приходит под разными именами: в карточке
  задачи это поле `user`, в `/work.getCheckListId` — `user_hash`.
- Удалённая задача не читается (`not found work`) и не возвращается списком
  даже с `is_delete=true` — восстановление только по известному id. Повторное
  удаление — HTTP 400 с картой ошибок по каждой задаче (WORK_0051).
- `/work/event/group` фактически требует `type` (NEW/SNOOZE/DELETE): default
  из спеки на сервере не срабатывает (WORK_0084).
- `/work/project/{id}/export` отдаёт не JSON, а готовый CSV (разделитель «;»).
- `PUT /chat/{hash}/title` и `PUT /chat/{hash}/description` в swagger помечены
  deprecated; `lenza_set_chat_title` и `lenza_set_chat_description` переведены
  на `PATCH /chat/{hash}`.
- Глобальный `/search` требует минимум 3 символа (`SEARCH_0007`); внутри чата
  (`/search/chat/{hash}`) ограничения нет.
- `DELETE /work/item/delete` и `PUT /work/item/restore` на сервере Lenza могут
  возвращать `HTTP 500 OTHER_0001` уже после применения операции (`DELETE /work.delWork`
  при этом отдаёт `OTHER_0002`); `lenza_work_delete` и `lenza_work_restore`
  выполняются без ретрая и при `500/OTHER_0001` проверяют фактическое состояние
  задачи через `GET /work/work/{id}`.
- Тред комментариев задачи создаётся автоматически вместе с задачей.

## Тесты

```bash
pytest              # 233 офлайн-теста, без сети и токена
pytest -m live      # 43 живых проверки против реального API
ruff check .
```

Живые тесты в обычный прогон не попадают и без токена пропускаются. Пишут они
только в отведённый тестовый канал, в чаты, которые создают сами, и в проект-
песочницу Work, который создают и удаляют сами (`SANDBOX_SPACE` в
`tests/test_live_work.py`) — всё созданное убирают за собой. Перед запуском
откройте `tests/test_live.py` и замените `TEST_CHANNEL` и `ALLOWED_USERS` на
свой, а в `test_live_work.py` — `SANDBOX_SPACE` и `ARSEN`.

CI (GitHub Actions): `ruff` плюс `pytest` на Python 3.10–3.14.

## Безопасность (Security)

- **Защита токена:** Токен `LENZA_TOKEN` предоставляет полный доступ к вашему аккаунту Lenza API. Никогда не сохраняйте реальный токен в открытый репозиторий.
- **Хранение секретов:** Файл `config.json` автоматически внесён в `.gitignore`. Для конфигурации используйте переменные окружения (`LENZA_TOKEN`) или создайте локальный `config.json` по шаблону `config.example.json`.

## Лицензия / License

Проект распространяется под лицензией [MIT](LICENSE).

Copyright (c) 2026 Airat Valiev.
