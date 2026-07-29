# План: инструменты проектов и задач (Work) для MCP-сервера Lenza

Изучение API выполнено 2026-07-29: swagger (`docs/lenza_api_swagger.yaml`, разделы
Work / Work_Event / Work_User, ~53 эндпоинта) + живые пробы на тестовом
проекте 264932 «Тест» (спейс 260352 «Shared Projects»).

## Что выяснено эмпирически (в swagger этого нет)

| Эндпоинт | Назначение | Обязательные параметры |
|---|---|---|
| `POST /work.addWork` | Создание задачи/подзадачи | `project_id`, `content`, **`status_id`** (без него «not found work status»). Опц.: `description`, `priority`, `parent_id` (подзадача) |
| `POST /work.editWork` | Редактирование текста задачи | `id`; `content`, `description` |
| `POST /work.addTag` | Создание тега | `title`, `project_id`, `color` (blue_1 → сохранился blue_3, цвета из своей базы) |
| `DELETE /work.delTag` | Удаление тега | `id` |
| `POST /work.addChecklist` | Пункт чек-листа | `work_id`, `content` |
| `POST /work.addProject` | Создание проекта | `space_id` (дальше по цепочке ошибок — `title`; не проверено созданием) |
| `POST /work.addSpace` | Создание спейса | `users` (CSV hash'ей; дальше не проверено) |

Проверено созданием и удалением: задача 61557, подзадача 61558, тег 2328, пункт
чек-листа 4882. После проб всё удалено, в проекте осталась только исходная задача 61425.

## Особенности раздела Work (отличаются от сообщений!)

- **Время в СЕКУНДАХ** (created_at 1785345445), не в микросекундах как у сообщений —
  `_ts_to_iso` применять нельзя, нужна нормализация по длине числа.
- ID задач/проектов/спейсов/тегов — **integer**, не hash.
- Ответ `addWork` — просто `{"response": 61557}` (голый id).
- Массивы в query — **CSV** (`explode: false`): `works=61557,61558`. Та же грабля,
  что была с `/chat/last_messages` — requests-список передавать нельзя.
- **Тред комментариев создаётся автоматически** при создании задачи: `thread_hash`
  в карточке есть сразу. Комментарий = обычное сообщение в этот тред — работают
  существующие `lenza_get_messages` / `lenza_send_message`.
- `GET /work/tag`, `/work.getTags` — **не существуют**; теги читаются из карточек
  задач и ответа `/work/works`.
- `/work/event/group` фактически **требует `type`** (NEW|SNOOZE|DELETE): default
  из спеки не срабатывает, без параметра — WORK_0084.
- Повторное удаление задачи: HTTP 400 с **per-work картой ошибок**
  `{"response":{"61557":{"errCode":"WORK_0051","errMsg":"not access work"}}}` —
  распаковщик ошибок должен это понимать.
- Пагинация `/work/works`: offset/limit, limit макс 100 (кламп на клиенте).
- `/work/project/{id}/access/user/{user_hash}` при смене прав делает проект
  **приватным** (предупреждение в спеке) — отразить в описании инструмента.
- Цвета статусов/тегов — из внутренней базы (`grey_1`, `green_2`, `blue_3`...),
  сервер может заменить запрошенный цвет на ближайший.

## Новый модуль `lenza/tools_work.py`

Префикс `lenza_work_*`. Конвенции как в соседних модулях: `client.get/post/...`,
`parsing.as_dicts`, кламп limit, docstring с границами и предупреждениями.

### Read (10 инструментов)

| Инструмент | API | Комментарий |
|---|---|---|
| `lenza_work_list_spaces` | `GET /work/list` | Спейсы + проекты + статусы-колонки; `archive=true` — архивные |
| `lenza_work_get_project` | `GET /work/project/{id}` | Карточка проекта |
| `lenza_work_list` | `GET /work/works` | Фильтры: project_id/space_id/work_id(подзадачи)/status_id[]/priority 0–6/deadline/user[]/tag[]/текст; sort+sort_type; my_created/my_assigned/my_collab/my_unread; view_child/view_closed/in_archive/is_delete; offset/limit≤100 |
| `lenza_work_get` | `GET /work/work/{id}` | Полная карточка: thread_hash, чек-лист, файлы, теги, parent_id |
| `lenza_work_get_by_link` | `GET /work/work/link` | По short_link (из карточки) |
| `lenza_work_my` | `GET /work.getWorskAssignedToMe` | «Мои задачи»: type todo/done/closed + фильтры |
| `lenza_work_list_tabs` | `GET /work/tab` | Табы/представления проекта или спейса |
| `lenza_work_events` | `GET /work/event/group` | Лента событий по задачам: **type обязателен**, фильтры mention/unread/executor; offset/limit≤100 |
| `lenza_work_event_count` | `GET /work/event/group/count` | Счётчики {new, snooze} |
| `lenza_work_history` | `GET /work/event/group/work/{id}/list` | История действий по задаче |

### Комментарии к задачам (1 инструмент)

`lenza_work_add_comment(work_id, text, mentions?)` — читает карточку, шлёт
сообщение в `thread_hash` через существующий helper отправки. Чтение
комментариев — существующим `lenza_get_messages(chat_hash=thread_hash)`;
в docstring `lenza_work_get` добавить явную подсказку об этом.

### Write — задачи (11 инструментов)

| Инструмент | API |
|---|---|
| `lenza_work_create` | `POST /work.addWork` (project_id, content, status_id; опц. description, priority 0–6, parent_id, deadline) |
| `lenza_work_update` | `POST /work.editWork` (id, content?, description?) |
| `lenza_work_set_status` | `PUT /work/item/status` (works CSV, status_id) — массово |
| `lenza_work_set_deadline` | `PUT /work/item/deadline` (works CSV, deadline; null — снять) |
| `lenza_work_set_priority` | `PUT /work/item/priority` (works CSV, 0–6) |
| `lenza_work_set_executors` | `POST/DELETE /work/item/executor` (works CSV, users CSV, action add/remove) |
| `lenza_work_set_followers` | `POST/DELETE /work/item/follower` |
| `lenza_work_set_tags` | `POST/DELETE /work/item/tag` + `lenza_work_create_tag` (`/work.addTag`), удаление тега `/work.delTag` |
| `lenza_work_add_checklist` | `POST /work.addChecklist` (work_id, content) |
| `lenza_work_delete` / `lenza_work_restore` | `DELETE /work/item/delete`, `PUT /work/item/restore` — per-work ошибки в ответе |
| `lenza_work_attach_file` | `POST/DELETE /work/{id}/file/{hash}` — связка с существующим `lenza_upload_file` |

### Write — проекты (5 инструментов)

| Инструмент | API | Примечание |
|---|---|---|
| `lenza_work_create_project` | `POST /work.addProject` | Параметры доуточнить пробами при реализации (space_id, title, ...) |
| `lenza_work_copy_project` | `POST /work/project/{id}/copy` | Флаги: access/field/tag/tab/status/setting |
| `lenza_work_set_user_access` | `PUT /work/project/{id}/access/user/{user_hash}` | type: USER/OWNER/MANAGER/MANAGER_PLUS; **делает проект приватным** — предупреждение |
| `lenza_work_delete_project` | `DELETE /work.delProject` | Необратимо — явное предупреждение в docstring |
| `lenza_work_set_statuses` | `POST/PUT /work/status`, `DELETE /work.delStatus` | Управление колонками канбана (draft/active/done/closed + color) |

`lenza_work_export_project` (`GET /work/project/{id}/export`) — выгрузка работ
в файл (read, в блок read или сюда).

### События (2 инструмента)

- `lenza_work_mark_event` — POST/DELETE `/work/event/group/work/{id}/read|snooze|delete`
  (action: read/unread/snooze/unsnooze/delete; snooze — timestamp).
- Подписки `PUT/DELETE /work/event/setting/subscription` (Types-Work-Event-Type)
  — **не делать**: настройка глобальная, ценность для агента сомнительна.
  Добавить, если попросят.

## Этапы

1. **Read (10)** + нормализация секунд→ISO и per-work ошибок в client/parsing,
   офлайн-тесты на зафиксированных payload'ах.
2. **Комментарий + write ядро задач (12)**: create/update/status/deadline/
   priority/executors/followers/tags/checklist/delete/restore/comment.
3. **Проекты (5)** + события (mark_event) + export.
4. **Живые smoke-тесты** (`pytest -m live`): песочница — проект 264932 «Тест»,
   созданное убирается в фикстурах (как в этапе 5 PLAN.md), неудачная уборка —
   предупреждение, не молчание. Write-пробы ТОЛЬКО в этом проекте.
5. **README + память**: счётчик инструментов 55 → ~83, раздел про Work,
   особенности API (секунды, CSV-массивы, обязательный status_id, per-work
   ошибки, автотред) — в CLAUDE-память проекта.

## Открытые вопросы при реализации (допробывать)

- Точный набор полей `work.addProject` / `work.addSpace` (цепочкой errCode).
- Завершение/редактирование пунктов чек-листа: `work.editChecklist` — 404,
  искать `work.finishChecklist` / `work.setChecklist` пробами.
- Принимает ли `addWork` сразу executors/followers/tags/deadline или только
  через `/work/item/*` после создания.
- `GET /work/space/{id}` и `/work/project/{id}` — формат ответа (для тестов).
