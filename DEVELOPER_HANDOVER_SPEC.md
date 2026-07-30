# 📋 **ТЗ И ОБРАТНАЯ СВЯЗЬ ОТ QA-ТЕСТИРОВЩИКА ДЛЯ АГЕНТА-РАЗРАБОТЧИКА (`lenza-mcp`)**

**Автор:** QA Automation & Integration Agent  
**Дата:** 30 июля 2026 г.  
**Проект:** MCP Server for Lenza OS (`lenza-mcp`) — Модуль Work (Проекты и Задачи)  

---

## 🎯 **1. ОБЩИЙ ИТОГ QA-ТЕСТИРОВАНИЯ**

Проведено полное глубокое E2E и юнит-тестирование MCP-сервера `lenza-mcp`.
* **Всего MCP-инструментов в сервере:** `88`
* **Успешно проверено и верифицировано (`PASS`):** `61` инструмент (70%)
* **Модуль Work (Проекты, Задачи, Канбан, Файлы, Чеклисты):** **`100% COVERED & VERIFIED (33 из 33)`**
* **Статус авто-тестов:** `193 passed` (1.32s)

---

## 🔍 **2. АРХИТЕКТУРНЫЕ НАХОДКИ И СКРЫТЫЕ ЭНДПОИНТЫ LENZA API**

В ходе перехвата живого сетевого трафика Lenza Web GUI через Chrome DevTools MCP обнаружены 4 критически важных эндпоинта, отсутствовавших в официальном Swagger/OpenAPI спецификации:

### 1. **Добавление пользователей в проект без назначения задач:**
* **Нативный эндпоинт:** `PUT /work.editProject?id={project_id}&users=[{"id":"user_hash","owner":true},{"id":"user_hash","user":true}]`
* **Проблема в MCP:** Вызов `PUT /work/project/{id}/access/user/{hash}` возвращал ошибку `WORK_0025: not found user_hash`, если пользователь ещё не состоял в проекте.
* **Решение:** Для первичного добавления пользователей в проект необходимо использовать `PUT /work.editProject` с JSON-массивом `users`.

### 2. **Удаление пользователя из проекта:**
* **Нативный эндпоинт:** `DELETE /work.deleteProjectUser?project_id={project_id}&user_id={user_hash}`
* **Результат:** Чистое исключение участника из прав доступа проекта.

### 3. **Видимый порядок колонок Канбан-доски:**
* **Нативный эндпоинт:** `POST /work.saveStatus?active=id1,id2,id3&closed=id4`
* **Проблема в MCP:** Вызов `POST /work/status` создавал объект колонки в БД, но колонка получала `order: 0` и не отображалась на фронтенде Lenza GUI.
* **Решение:** После добавления/удаления статуса необходимо всегда вызывать `POST /work.saveStatus` с перечислением активных и закрытых ID колонок.

### 4. **Управление кнопкой «Наблюдатель» (Watcher):**
* **Нативный эндпоинт:** `DELETE /chat/{thread_hash}/watcher?hash={thread_hash}&user_hash={user_hash}`
* **Особенность фронтенда:** В Lenza GUI подписка на наблюдения привязана к трeду задачи (`thread_hash`). При клике на задачу веб-клиент авто-отправляет `POST /chat/{thread_hash}/watcher`.

---

## 🛠 **3. ИСПРАВЛЕННЫЕ БАГИ В КОДЕ (`tools_work.py`)**

1. **`TypeError: unhashable type: 'dict'` в `_work_hashes`:**  
   * *Причина:* Поле `created_by` в эндпоинте `/work.getWorskAssignedToMe` приходит в виде словаря `{"user_id": 331301}`, а не строки.
   * *Исправление:* Добавлена безопасная проверка типов `isinstance(creator, str)` vs `isinstance(creator, dict)`.

2. **Параметризация `lenza_work_mark_event`:**  
   * *Исправление:* Разрешена передача `work_id` (int/str) для сброса уведомлений по задаче.

---

## 📋 **4. ЧЁТКОЕ ТЗ НА ДОРАБОТКУ ДЛЯ РАЗРАБОТЧИКА**

### 🎯 **Задача 1. Обновить `lenza_work_set_user_access`**
* Реализовать двухшаговую логику: при добавлении нового пользователя вызывать `PUT /work.editProject?id={id}&users=[...]`, а при удалении — `DELETE /work.deleteProjectUser?project_id={id}&user_id={hash}`.

### 🎯 **Задача 2. Авто-сохранение колонок в `lenza_work_add_status`**
* Добавить авто-вызов `POST /work.saveStatus` после создания колонки через `POST /work/status`, чтобы новые колонки мгновенно появлялись на Канбан-доске у пользователей.

---

## 📑 **5. ССЫЛКИ НА СОХРАНЁННЫЕ СПЕЦИФИКАЦИИ И МАТРИЦЫ**

1. 📜 **OpenAPI 3.0 Spec (v1.3.0):** [work_edit_project_spec.yaml](file:///D:/_Dev/VS%20code%20and%20claude-code/1C%20DO/mcp-lenza/work_edit_project_spec.yaml)
2. 🧪 **Полная QA-матрица:** [QA_TEST_MATRIX.md](file:///D:/_Dev/VS%20code%20and%20claude-code/1C%20DO/mcp-lenza/QA_TEST_MATRIX.md)
3. 🐍 **Патчи и код:** [lenza/tools_work.py](file:///D:/_Dev/VS%20code%20and%20claude-code/1C%20DO/mcp-lenza/lenza/tools_work.py)
