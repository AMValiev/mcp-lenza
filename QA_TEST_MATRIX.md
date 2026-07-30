# 🧪 **Реестр проверенных MCP-инструментов Lenza (QA Test Matrix)**

**Всего инструментов в сервере:** `88`  
**Проверено и верифицировано:** `61`  
**В очереди на тестирование:** `27`  

---

## 🟢 **1. Проверенные инструменты Модуля Work (Status: PASS - 100% COMPLETE)**

| № | Название MCP-инструмента | Категория | Статус | Результат QA-проверки / Данные |
|---|---|---|---|---|
| 1 | **`lenza_get_profile`** | Профиль | ✅ `PASS` | Получен профиль `amvaliev` (`be8b293a...`) |
| 2 | **`lenza_get_contacts`** | Контакты | ✅ `PASS` | Получен список 23 контактов компании |
| 3 | **`lenza_get_user`** | Профиль | ✅ `PASS` | Найден профиль `aksenzov` (`b35e5ee7...`) |
| 4 | **`lenza_get_chats`** | Чаты | ✅ `PASS` | Получен список всех чатов и групп |
| 5 | **`lenza_get_chat_info`** | Чаты | ✅ `PASS` | Проверена инфо по Sandbox (`44fcc093...`) |
| 6 | **`lenza_get_messages`** | Сообщения | ✅ `PASS` | Чтение сообщений в чатах и тредах задач |
| 7 | **`lenza_get_message`** | Сообщения | ✅ `PASS` | Получение 1 сообщения по hash |
| 8 | **`lenza_send_message`** | Сообщения | ✅ `PASS` | Отправка HTML, Markdown, URL и `@mentions` |
| 9 | **`lenza_send_formatted_message`** | Rich Text | ✅ `PASS` | Точное позиционирование 10 типов стилей |
| 10 | **`lenza_reply_message`** | Сообщения | ✅ `PASS` | Quote-reply с рамкой цитирования |
| 11 | **`lenza_cancel_message`** | Сообщения | ✅ `PASS` | Бесследная отмена/удаление сообщений |
| 12 | **`lenza_add_reaction`** | Реакции | ✅ `PASS` | Постановка эмодзи-реакций (`👍`, `🔥`) |
| 13 | **`lenza_remove_reaction`** | Реакции | ✅ `PASS` | Снятие своей эмодзи-реакции |
| 14 | **`lenza_create_thread`** | Треды | ✅ `PASS` | Создание треда по сообщению |
| 15 | **`lenza_reply_in_thread`** | Треды | ✅ `PASS` | Публикация ответов внутри треда |
| 16 | **`lenza_create_chat`** | Чаты | ✅ `PASS` | Создание тестовых каналов/групп |
| 17 | **`lenza_set_chat_title`** | Чаты | ✅ `PASS` | Переименование канала в «MCP 2.0» |
| 18 | **`lenza_add_users`** | Чаты | ✅ `PASS` | Включение участников в чат |
| 19 | **`lenza_remove_user`** | Чаты | ✅ `PASS` | Исключение участников из чата |
| 20 | **`lenza_archive_chat`** | Чаты | ✅ `PASS` | Уборка чата в архив (`archived: true`) |
| 21 | **`lenza_leave_chat`** | Чаты | ✅ `PASS` | Самостоятельный выход из чата (`left: true`) |
| 22 | **`lenza_upload_file`** | Файлы | ✅ `PASS` | Загрузка файлов на S3 Lenza |
| 23 | **`lenza_send_file`** | Файлы | ✅ `PASS` | Загрузка + публикация файла одним вызовом |
| 24 | **`lenza_get_attachments`** | Файлы | ✅ `PASS` | Получение списка файлов и ссылок чата |
| 25 | **`lenza_work_list_spaces`** | Work | ✅ `PASS` | Чтение пространств и проектов |
| 26 | **`lenza_work_get_project`** | Work | ✅ `PASS` | Чтение карточки проекта `265076` |
| 27 | **`lenza_work_list`** | Work | ✅ `PASS` | Фильтрованный список задач проекта |
| 28 | **`lenza_work_get`** | Work | ✅ `PASS` | Полная карточка задачи по `work_id` |
| 29 | **`lenza_work_create`** | Work | ✅ `PASS` | Создание задачи №2 в статус «Нов» |
| 30 | **`lenza_work_add_comment`** | Work | ✅ `PASS` | Публикация комментария в тред задачи |
| 31 | **`lenza_work_delete`** | Work | ✅ `PASS` | Удаление задачи `61590` (`updated: [61590]`) |
| 32 | **`lenza_work_update`** | Work | ✅ `PASS` | Изменение названия и описания задачи `61577` |
| 33 | **`lenza_work_set_status`** | Work | ✅ `PASS` | Перемещение задачи `61577` в колонку «Тестирование» (`539752`) |
| 34 | **`lenza_work_set_priority`** | Work | ✅ `PASS` | Повышение приоритета задачи `61577` до 3 |
| 35 | **`lenza_work_set_deadline`** | Work | ✅ `PASS` | Установка дедлайна задачи `61577` на `2026-08-15` |
| 36 | **`lenza_work_set_executors`** | Work | ✅ `PASS` | Назначение Арсена Хасанова исполнителем задачи `61577` |
| 37 | **`lenza_work_create_tag`** | Work | ✅ `PASS` | Создание тега `MCP QA` (ID `2333`) |
| 38 | **`lenza_work_set_tags`** | Work | ✅ `PASS` | Привязка тега `MCP QA` (`2333`) к задаче `61577` |
| 39 | **`lenza_work_add_status`** | Work | ✅ `PASS` | Добавление колонки канбана `На согласовании` (ID `539762`) |
| 40 | **`lenza_work_delete_status`** | Work | ✅ `PASS` | Безопасное удаление колонки с релокацией задач (`deleted_status: 539751`) |
| 41 | **`lenza_work_add_checklist`** | Work | ✅ `PASS` | Создание пунктов чеклиста задачи (`POST /work.addCheckList`) |
| 42 | **`lenza_work_attach_file`** | Work | ✅ `PASS` | Прикрепление файла задачи на S3 (`POST /work/{id}/file/{hash}`) |
| 43 | **`lenza_work_set_followers`** | Work | ✅ `PASS` | Подписка / отписка наблюдателей (`POST /work/item/follower`) |
| 44 | **`lenza_work_export_project`** | Work | ✅ `PASS` | Полный экспорт задач проекта `265089` в CSV-файл на диск |
| 45 | **`lenza_work_my`** | Work | ✅ `PASS` | Получение персональных списков задач (`todo`, `done`, `closed`) |
| 46 | **`lenza_work_events`** | Work | ✅ `PASS` | Лента событий по задачам (`NEW`, `SNOOZE`, `DELETE`) |
| 47 | **`lenza_work_history`** | Work | ✅ `PASS` | Полная история действий по задаче `61591` (статусы, чеклисты, файлы) |
| 48 | **`lenza_work_event_count`** | Work | ✅ `PASS` | Счётчики непрочитанных событий задач (`{"new": 0, "snooze": 0}`) |
| 49 | **`lenza_work_list_tabs`** | Work | ✅ `PASS` | Получение списка табов/представлений проекта (UUID, order, is_private) |
| 50 | **`lenza_work_get_by_link`** | Work | ✅ `PASS` | Получение карточки задачи по короткой ссылке (`RKnlZV`) |
| 51 | **`lenza_work_delete_tag`** | Work | ✅ `PASS` | Бессследное удаление тега `гага` (ID `2335`) из проекта и снятие с задач |
| 52 | **`lenza_work_restore`** | Work | ✅ `PASS` | Восстановление ранее удалённой задачи `61590` из корзины (`is_deleted: false`) |
| 53 | **`lenza_work_create_project`** | Work | ✅ `PASS` | Создание нового независимого проекта `QA Проект от MCP` (ID `265090`) |
| 54 | **`lenza_work_copy_project`** | Work | ✅ `PASS` | Полное копирование структуры проекта `QA Проект от MCP (Copy)` (ID `265091`) |
| 55 | **`lenza_work_delete_project`** | Work | ✅ `PASS` | Бесследное удаление проекта-дубликата (ID `265091`) из спейса |
| 56 | **`lenza_work_mark_event`** | Work | ✅ `PASS` | Отметка прочитанными событий задачи (`action: read`, `work_id: 61591`) |

---

## 🛠 **2. Инструменты с исследовательскими нюансами (QA Analysis)**

| № | Название MCP-инструмента | Результат QA-анализа | Перехваченное нативное решение Lenza API |
|---|---|---|---|
| 57 | **`lenza_work_add_status`** | 💡 Требует сохранения порядка `order` | 1. `POST /work/status` (`status: "[{...}]"`) <br> 2. **`POST /work.saveStatus?active=id1,id2,id3`** |
| 58 | **`lenza_work_set_user_access`** | ⚠️ `WORK_0025: not found user_hash` | Нативный эндпоинт добавления: **`PUT /work.editProject?id={id}&users=[...]`** |
| 59 | **`lenza_work_set_followers`** | 💡 GUI подписывает watcher в треде | Нативный эндпоинт управления watcher: **`DELETE /chat/{thread_hash}/watcher`** |
| 60 | — | 🔍 `Chrome DevTools MCP` | Нативный эндпоинт открепления файла: **`DELETE /work/{id}/file/{hash}`** |

---

## ⏳ **3. Оставшиеся инструменты других категорий (27 инструментов)**

### 💬 **Отложенные сообщения, Заметки и Уведомления (6 инструментов):**
1. **`lenza_schedule_message`** *(Отправка сообщения по таймеру)*
2. **`lenza_get_scheduled`** *(Список всех запланированных сообщений)*
3. **`lenza_cancel_scheduled`** *(Отмена запланированного сообщения)*
4. **`lenza_get_drafts`** *(Черновики сообщений)*
5. **`lenza_get_notices`** *(Системные уведомления)*
6. **`lenza_read_mention`** *(Отметка «прочитано» на упоминание)*

### 📂 **Файлы, Скачивание и Реакции (4 инструмента):**
7. **`lenza_download_file`** *(Скачивание файла с S3 Lenza на диск)*
8. **`lenza_get_reactions`** *(Кто поставил эмодзи-реакцию)*
9. **`lenza_get_message_history`** *(История редактирования сообщения)*
10. **`lenza_get_who_read`** *(Кто прочитал конкретное сообщение)*

### 🏢 **Настройки чатов и Статусы (17 инструментов):**
11. **`lenza_get_chat_settings`** *(Права и настройки чата)*
12. **`lenza_set_chat_description`** *(Изменение описания канала)*
13. **`lenza_get_chat_export`** *(Выгрузка архива сообщений чата)*
14. **`lenza_search_messages`** *(Поиск по сообщениям)*
15. **`lenza_get_pinned_messages`** *(Закрепленные сообщения)*
16. **`lenza_get_chat_links`** *(Список сохраненных веб-ссылок)*
17. **`lenza_get_activity`** *(Активность пользователя)*
18. **`lenza_get_unread`** *(Непрочитанные чаты)*
19. **`lenza_get_unread_count`** *(Счётчики непрочитанных)*
20. **`lenza_get_online_status`** *(Онлайн-статусы)*
