# Lenza Api Documentation

**Base URL**: `https://api.lenzaos.com`  
**Version**: 0 (synced 2026-12-18)  
**Coverage**: 746 paths, 885 operations

## Table of Contents
- [Activity (2 endpoints)](#tag-activity)
- [Arena (34 endpoints)](#tag-arena)
- [Arena_Banner (2 endpoints)](#tag-arena-banner)
- [Arena_Invite (5 endpoints)](#tag-arena-invite)
- [Arena_Notification (1 endpoints)](#tag-arena-notification)
- [Arena_Role (13 endpoints)](#tag-arena-role)
- [Arena_Section (4 endpoints)](#tag-arena-section)
- [Arena_Settings (5 endpoints)](#tag-arena-settings)
- [Arena_User (19 endpoints)](#tag-arena-user)
- [Assistant (9 endpoints)](#tag-assistant)
- [Auth (3 endpoints)](#tag-auth)
- [Biz (7 endpoints)](#tag-biz)
- [Bookmark (9 endpoints)](#tag-bookmark)
- [Bridge (2 endpoints)](#tag-bridge)
- [Chat (118 endpoints)](#tag-chat)
- [Chat_Draft (4 endpoints)](#tag-chat-draft)
- [Chat_Get (21 endpoints)](#tag-chat-get)
- [Chat_Settings (12 endpoints)](#tag-chat-settings)
- [Chat_Tag (7 endpoints)](#tag-chat-tag)
- [Chat_User (6 endpoints)](#tag-chat-user)
- [Company (65 endpoints)](#tag-company)
- [Company_Activity (1 endpoints)](#tag-company-activity)
- [Company_Invite (5 endpoints)](#tag-company-invite)
- [Company_Settings (26 endpoints)](#tag-company-settings)
- [Company_User (9 endpoints)](#tag-company-user)
- [Company_User_Profile (7 endpoints)](#tag-company-user-profile)
- [Decoration (3 endpoints)](#tag-decoration)
- [File (4 endpoints)](#tag-file)
- [Folder (5 endpoints)](#tag-folder)
- [Gif (3 endpoints)](#tag-gif)
- [Integration (15 endpoints)](#tag-integration)
- [Integration_Install (5 endpoints)](#tag-integration-install)
- [Integration_Webhook (5 endpoints)](#tag-integration-webhook)
- [Jwks (1 endpoints)](#tag-jwks)
- [Link (4 endpoints)](#tag-link)
- [Location (2 endpoints)](#tag-location)
- [Login (29 endpoints)](#tag-login)
- [Login_Auth (3 endpoints)](#tag-login-auth)
- [Login_Bridge (5 endpoints)](#tag-login-bridge)
- [Login_Code (2 endpoints)](#tag-login-code)
- [Login_Company (3 endpoints)](#tag-login-company)
- [Login_Invite (7 endpoints)](#tag-login-invite)
- [Login_User (1 endpoints)](#tag-login-user)
- [Message (47 endpoints)](#tag-message)
- [Message_Scheduled (5 endpoints)](#tag-message-scheduled)
- [Moderation (1 endpoints)](#tag-moderation)
- [Notice (6 endpoints)](#tag-notice)
- [Pay (31 endpoints)](#tag-pay)
- [Pay_Company (18 endpoints)](#tag-pay-company)
- [Pay_User (12 endpoints)](#tag-pay-user)
- [Profile (116 endpoints)](#tag-profile)
- [Profile_Settings (13 endpoints)](#tag-profile-settings)
- [PublicApi (26 endpoints)](#tag-publicapi)
- [Push (6 endpoints)](#tag-push)
- [Search (3 endpoints)](#tag-search)
- [Section (10 endpoints)](#tag-section)
- [Sso (10 endpoints)](#tag-sso)
- [Sticker (13 endpoints)](#tag-sticker)
- [Storage (18 endpoints)](#tag-storage)
- [Sync (10 endpoints)](#tag-sync)
- [System (38 endpoints)](#tag-system)
- [System_Bridge (16 endpoints)](#tag-system-bridge)
- [System_Videorooms (14 endpoints)](#tag-system-videorooms)
- [Team (21 endpoints)](#tag-team)
- [Thread (6 endpoints)](#tag-thread)
- [User (22 endpoints)](#tag-user)
- [Voice (2 endpoints)](#tag-voice)
- [Work (118 endpoints)](#tag-work)
- [WorkTest (9 endpoints)](#tag-worktest)
- [Work_Event (15 endpoints)](#tag-work-event)
- [Work_User (1 endpoints)](#tag-work-user)
- [assistant-internal (1 endpoints)](#tag-assistant-internal)

---

<a id="tag-activity"></a>
## Tag: Activity

### `GET` `/activity`
**Summary**: Панель активности  
**Operation ID**: `012f5a7ae1a01ffe5c14e828d3492156`  

#activity

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | Array of `Ref: Types-Chat-Activity-Type` | Yes | Тип выбираемых данных |
| `unread` | `query` | `boolean` | No | Только без прочитки (при false возвращает все) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/activity/{hash}`
**Summary**: Активность по hash  
**Operation ID**: `99115bf818597cf06c6f07d4ae29cc1f`  

#activity

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-arena"></a>
## Tag: Arena

### `GET` `/arena`
**Summary**: Список серверов с вашей подпиской  
**Operation ID**: `f5f55e73c0e9cf5c868ee8d41f5010fc`  

### `POST` `/arena`
**Summary**: Создать сервер  
**Operation ID**: `6e979d162b4833330f683da9e2213ffa`  

Создаёт новый сервер (арену) и делает его владельца роли OWNER. Возвращает объект созданного сервера. Недоступно для company-токена — OTHER_0888 (404).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `body (multipart/form-data)` | `string` | Yes | Имя сервера: 3–64 символа после нормализации (пробелы по краям снимаются, повторные схлопываются, нижний регистр). Подстрока `lenza` запрещена; отклоняются имена, выдающие сервер за сам сервис (`support`, `help`, `admin`, `moderator`, `staff`, `official`), и запрещённая лексика. Остальные названия разрешены. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание сервера: пробелы по краям снимаются, повторные схлопываются. Не более 1024 символов; значение длиннее не отклоняется, но сохраняется усечённым до 1024 (HTTP 200, ошибки нет). |
| `position` | `body (multipart/form-data)` | `number` | No | Позиция в вашем левом списке. Пустое значение — сразу после последнего сервера пользователя, если серверов нет — 500. |
| `avatar` | `body (multipart/form-data)` | `string` | No | UUID аватара (файл, загруженный отдельным методом). Некорректный UUID молча игнорируется — сервер создаётся без аватара. |

### `GET` `/arena/list`
**Summary**: Список все публичных серверов  
**Operation ID**: `f7e41624da916ea3e5ebfd9a80b64b4f`  

Каждый сервер с признаком `banned`: текущий пользователь забанен на нём и вход закрыт.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/arena/validate/name`
**Summary**: Проверка имени  
**Operation ID**: `b37c1fed39d0c6796a609eb32859d55f`  

Проверяет, допустимо ли имя для нового сервера: формат, длина и занятость. Возвращает `true`, если имя свободно.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Имя сервера для проверки: 3–64 символа после нормализации (пробелы по краям снимаются, повторные схлопываются, нижний регистр), без подстроки `lenza`. Разрешено по умолчанию: отклоняются только имена, выдающие сервер за сам сервис, и запрещённая лексика. Невалидное имя — ARENA_0164, HTTP 422. |

### `GET` `/arena/{hash_server}`
**Summary**: Информация о сервере  
**Operation ID**: `385a65d85fc7d9da2f4d0026921fd524`  

Ответ отдаётся с ETag и Cache-Control: private, no-cache: повторный запрос с If-None-Match получает 304 без тела, доступ при этом проверяется каждый раз. ETag меняется при любом изменении тела (в т.ч. count_user и непрочитанных).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `PATCH` `/arena/{hash_server}`
**Summary**: Изменить настройки сервера  
**Operation ID**: `98a9bee9ebbf8ff130d399f71c6bd92b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `name` | `body (multipart/form-data)` | `string` | No | Новое наименование: 3–64 символа после нормализации. Имя, совпадающее с текущим, принимается без ограничений — легаси-серверам с короткими именами разрешено сохранение без переименования |
| `description` | `body (multipart/form-data)` | `string` | No | Описание |

### `POST` `/arena/{hash_server}/avatar/{hash_avatar}`
**Summary**: Назначить аватарку  
**Operation ID**: `e963044ea3eb741e37852404b2133b1b`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_avatar` | `path` | `string` | Yes |  |

### `DELETE` `/arena/{hash_server}/background`
**Summary**: Удалить фон  
**Operation ID**: `f80cafa7d894428820f00afca449676e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/background/{hash_background}`
**Summary**: Назначить фон  
**Operation ID**: `0d42052eceefa4045eab844d94f9399b`  

Перед загрузкой фона получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_background` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/confirm_join`
**Summary**: Подтверждать вход на сервер. только для приватного  
**Operation ID**: `14e536651d1c509074ec827eb533c1b0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `DELETE` `/arena/{hash_server}/delete`
**Summary**: Удалить сервер  
**Operation ID**: `afab1f253793e594e962411f03e4763b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `code` | `body (multipart/form-data)` | `integer` | Yes |  |

### `GET` `/arena/{hash_server}/delete`
**Summary**: Удалить сервер. запрос кода  
**Operation ID**: `72b972117928302a37d17f60b38730a0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/name` *(DEPRECATED)*
**Summary**: Переименовать  
**Operation ID**: `d39807fbc5af0f4048f81e64b995c928`  

Переименование сервера. Возвращает `true`, при успехе участникам уходит событие `arena_edit`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `value` | `body (multipart/form-data)` | `string` | Yes | Новое имя сервера: 3–64 символа после нормализации (пробелы по краям снимаются, повторные схлопываются, нижний регистр), без подстроки `lenza`. Имя, совпадающее с текущим, принимается без ограничений — легаси-серверам с короткими именами разрешено сохранение без переименования. Пустое значение — ARENA_0086, имя, выдающее сервер за сам сервис, или запрещённая лексика — ARENA_0136, прочие нарушения формата (-1…-4) — ARENA_0129. |

### `GET` `/arena/{hash_server}/owner`
**Summary**: Сменить владельца сервера. запрос кода  
**Operation ID**: `a2569453c77a90cc069fd600ad3e989e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/owner`
**Summary**: Сменить владельца сервера.  
**Operation ID**: `b0c75aab5e5d2c63c1ea432439b4830f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `code` | `body (multipart/form-data)` | `integer` | Yes |  |
| `user_hash` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/position`
**Summary**: Установить позицию сервера в списке  
**Operation ID**: `2abeb703a74444ee9508b786e97afcaa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `number` | Yes | Порядковый номер |

### `PUT` `/arena/{hash_server}/private`
**Summary**: Сделать сервер приватный  
**Operation ID**: `f63ff815d9c390379a8aba8c74eb88ab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/public`
**Summary**: Сделать сервер публичным  
**Operation ID**: `4ef4272d8234e021d6eeb0696a95346b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `GET` `/arena/{hash_server}/settings/automod`
**Summary**: Получить правила Автомода сервера  
**Operation ID**: `7a13818fc69c3299ac10a73a6ceac527`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера Арены, которому принадлежит правило. |

### `POST` `/arena/{hash_server}/settings/automod`
**Summary**: Создать правило Автомода сервера  
**Operation ID**: `f41ff662e6872ec49bc0d91a205a1c9a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера Арены, которому принадлежит правило. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `DELETE` `/arena/{hash_server}/settings/automod/{rule_id}`
**Summary**: Удалить правило Автомода сервера  
**Operation ID**: `c50a6c2989533b51ddcc97ffaac4254e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера Арены, которому принадлежит правило. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `GET` `/arena/{hash_server}/settings/automod/{rule_id}`
**Summary**: Получить правило Автомода сервера  
**Operation ID**: `a34382ccaedee1739fe06c265206e1d0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера Арены, которому принадлежит правило. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `PATCH` `/arena/{hash_server}/settings/automod/{rule_id}`
**Summary**: Изменить правило Автомода сервера  
**Operation ID**: `fb78d978278a6d795706a0c66c85835e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера Арены, которому принадлежит правило. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `PUT` `/arena/{hash_server}/settings/disable_profile_decorations`
**Summary**: Запретить оформление профилей на сервере  
**Operation ID**: `b29ef460573949a79171b7e1b23cb9d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/arena/{hash_server}/settings/message_abuse_moderation`
**Summary**: Установить дефолт модерации угроз в каналах Arena-сервера  
**Operation ID**: `83534e8e8296bc4882dc6387bf047593`  

Дефолт модерации угроз для каналов сервера (OFF/BLOCK). Каналы могут переопределять его через настройку канала (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация угроз в каналах Arena-сервера (Stage 1). OFF - выключена, BLOCK - создание сообщения запрещено |

### `PUT` `/arena/{hash_server}/settings/message_content_moderation`
**Summary**: Установить дефолт модерации лексики в каналах Arena-сервера  
**Operation ID**: `4ce08f237e0dba4dfe0327313f5cd20a`  

Дефолт модерации нежелательной лексики для каналов сервера (OFF/MASK/BLOCK). На публичных серверах без выбранной настройки действует BLOCK (проставляется при переходе сервера в публичные). Каналы могут переопределять его через настройку канала (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация нежелательной лексики в каналах Arena-сервера (Stage 1). OFF - выключена, MASK - запрещённые слова заменяются символами, BLOCK - создание сообщения запрещено. На публичных серверах (private=false) без выбранной настройки действует BLOCK |

### `PUT` `/arena/{hash_server}/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов Arena-сервера (дополняет встроенный)  
**Operation ID**: `3c671aea24350cc0e35850854e0a699a`  

Дополнительные стоп-слова для Stage 1 в каналах сервера. Применяются вместе со встроенным словарём.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `PUT` `/arena/{hash_server}/settings/message_spam_moderation`
**Summary**: Установить дефолт модерации рекламы в каналах Arena-сервера  
**Operation ID**: `2cbcb2e0b61af204421d5eed901ff7e1`  

Дефолт модерации рекламы, контактов и ссылок для каналов сервера (OFF/BLOCK). Каналы могут переопределять его через настройку канала (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация рекламы, контактов и ссылок в каналах Arena-сервера (Stage 1). OFF - выключена, BLOCK - создание сообщения запрещено |

### `PUT` `/arena/{hash_server}/settings/message_toxicity_moderation`
**Summary**: Установить дефолт ML-модерации токсичности в каналах Arena-сервера  
**Operation ID**: `1764708a0cbfc44230de4df112af13b7`  

Дефолт асинхронной ML-модерации токсичности для каналов сервера (OFF/DETECT). Каналы могут переопределять его (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Асинхронная ML-модерация токсичности/оскорблений в каналах Arena-сервера (Stage 2). OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании |

### `PUT` `/arena/{hash_server}/settings/office_online_allowed`
**Summary**: Разрешить открытие документов сервера в Office Online  
**Operation ID**: `3cdf47efd02827d3f5272be1a9fa5dd2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `DELETE` `/arena/{hash_server}/settings/wallpaper`
**Summary**: Снять обои сервера (файл и пресет)  
**Operation ID**: `2941649399ecc92eefa17e63596505dd`  

Снимает активный файл и сбрасывает пресет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/settings/wallpaper`
**Summary**: Применить файл обоев сервера  
**Operation ID**: `be1d6cb8b427e5a8f31c39b4b5e64386`  

Применяет загруженный файл обоев ко всем чатам сервера. Файл должен быть загружен текущим пользователем

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/arena/{hash_server}/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев сервера  
**Operation ID**: `f18ef1c5bce4b83ed8582c20a5838d15`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PUT` `/arena/{hash_server}/unread_mode`
**Summary**: Режим счётчика непрочитанных на сервере: только упоминания или все сообщения  
**Operation ID**: `ed7b5b6acd5aaba13a520de407bf8033`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `mode` | `query` | `Ref: Types-Arena-User-UnreadMode` | Yes |  |

---

<a id="tag-arena-banner"></a>
## Tag: Arena_Banner

### `GET` `/arena/banner/invite`
**Summary**: Был ли показан баннер приглашения пользователей  
**Operation ID**: `9ad3abea9079e61eead6dbcc029ba4c0`  

### `PUT` `/arena/banner/invite`
**Summary**: Поставить отметку был показан баннер приглашения  
**Operation ID**: `68e47c62e03becb38b87d44737a92cb9`  

---

<a id="tag-arena-invite"></a>
## Tag: Arena_Invite

### `GET` `/arena/invite/check`
**Summary**: Проверка кода инвайта  
**Operation ID**: `987636e7c51a7793fb567e62fcac2270`  

После проверки. если он есть. выполняйте метод входа из раздела USER

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `query` | `string` | Yes | Код приглашения из ссылки: 6 символов `[0-9A-Za-z]`, регистр значим. Формат в API не проверяется — несовпадение даёт ARENA_0037. Не более 255 символов. |

### `GET` `/arena/{hash_server}/invite`
**Summary**: Список инвайтов на сервере  
**Operation ID**: `1ad5d0e8b352939f88e722a4c9f1bb32`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `email` | `query` | `boolean` | No | Показать только email приглашения |

### `POST` `/arena/{hash_server}/invite`
**Summary**: Создать новую ссылку приглашения на сервер  
**Operation ID**: `39b0b80841987171e734638a198267bb`  

Если передаете email, то параметр limit_reg станет 1

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `limit_reg` | `body (multipart/form-data)` | `integer` | No | Максимальное число регистраций по ссылке: не более 2 000 000 (сверх — ARENA_0144). Пустое значение или 0 — лимита нет. При указанном `email` лимит принудительно равен 1. |
| `expired_at` | `body (multipart/form-data)` | `integer` | No | Срок действия приглашения, unix-time в секундах (UTC). Пустое значение — бессрочно. |
| `email` | `body (multipart/form-data)` | `string` | No | E-mail приглашаемого: не более 255 символов, формат — локал@домен.ТЛД, ТЛД 2-6 символов, кириллица допустима. Некорректный адрес молча игнорируется (письмо не отправляется). При указанном e-mail `limit_reg` принудительно равен 1. |
| `custom_roles` | `body (multipart/form-data)` | Array of `string` | No | UUID ролей, в которые будет добавлен приглашённый (только публичные роли типа CUSTOM). Несуществующие и приватные роли молча отбрасываются. |

### `DELETE` `/arena/{hash_server}/invite/{hash_invite}`
**Summary**: Удалить приглашение  
**Operation ID**: `1aa957b4fdc62c2fb216786140dc66bf`  

При удалении is_default будет создана новая ссылка

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_invite` | `path` | `string` | Yes |  |

### `PATCH` `/arena/{hash_server}/invite/{hash_invite}`
**Summary**: Редактирование приглашения  
**Operation ID**: `bc52bb59596586b20b265d7b7828cca5`  

Редактирование приглашения: изменяются только переданные поля, пустая строка снимает лимит регистраций и срок действия. Если не передано ни одного поля — ARENA_0142.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_invite` | `path` | `string` | Yes | UUID приглашения |
| `limit_reg` | `body (multipart/form-data)` | `integer` | No | Максимальное число регистраций по ссылке: не более 2 000 000 (сверх — ARENA_0143). Пустая строка снимает лимит. |
| `expired_at` | `body (multipart/form-data)` | `integer` | No | Срок действия приглашения, unix-time в секундах (UTC). Пустая строка — бессрочно. |
| `custom_roles` | `body (multipart/form-data)` | Array of `string` | No | UUID публичных ролей типа CUSTOM. Если хотя бы одна роль недоступна (не найдена, приватная, другой сервер) — ARENA_0145. Пустое значение очищает список ролей. |

---

<a id="tag-arena-notification"></a>
## Tag: Arena_Notification

### `PUT` `/arena/{hash_server}/notification/type`
**Operation ID**: `c5451f2e94babb3e49afdb374e645b70`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `type` | `query` | `Ref: Types-Chat-Notification-Type` | Yes |  |

---

<a id="tag-arena-role"></a>
## Tag: Arena_Role

### `GET` `/arena/{hash_server}/role`
**Operation ID**: `8b40be9daef481ca8f8e18a0dd8bee01`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/role`
**Summary**: Добавить роль  
**Operation ID**: `e9125b958f8a95a27d2cfafdcf444dd5`  

Создаёт пользовательскую роль (type=CUSTOM) на сервере. Возвращает объект созданной роли. Если не передан ни один из параметров — ARENA_0153.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `name` | `body (multipart/form-data)` | `string` | No | Название роли, не более 255 байт — лимит считается в байтах, для кириллицы это фактически ~85 символов. Сверх лимита роль не создаётся — ARENA_0081. |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет роли (CSS), не более 50 байт. Формат значения не валидируется. Сверх лимита роль не создаётся — ARENA_0081. |
| `mention` | `body (multipart/form-data)` | `string` | No | Имя для упоминания, не более 255 байт. Символ `@` вырезается, пробелы заменяются на `_`, регистр приводится к нижнему. Уникально в рамках сервера; занято для ролей OWNER и MEMBER (`all`). Сверх лимита или при занятом имени — ARENA_0081. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание роли, не более 255 байт. Сверх лимита роль не создаётся — ARENA_0081. |
| `private` | `body (multipart/form-data)` | `boolean` | No | Приватная роль: видна только её участникам. |
| `show_separate` | `body (multipart/form-data)` | `boolean` | No | Показывать роль отдельным блоком в списке участников. |
| `allow_mention` | `body (multipart/form-data)` | `boolean` | No | Разрешить упоминание этой роли. |
| `position` | `body (multipart/form-data)` | `integer` | No | Позиция роли в списке. Пустое значение — сразу после последней роли сервера, иначе 501. |

### `GET` `/arena/{hash_server}/role/chat/{hash_chat}`
**Summary**: Список ролей чата  
**Operation ID**: `8f0608b93677fe6fe6393a2927493ccb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/role/position`
**Summary**: Переставить роли  
**Operation ID**: `b013140a8ed3248526780b950676c0ea`  

Переставить роли одним запросом. `role` — UUID ролей сверху вниз: ровно все роли типа CUSTOM, которые ниже твоей высшей роли (владельцу — все CUSTOM), каждая один раз; иначе (в т.ч. невалидный UUID или повтор) ARENA_0198. Роли выше твоей, «все участники» (MEMBER) и владелец не двигаются: переставленные роли получают прежние позиции друг друга. Запрос идёт под замком сервера — две перестановки не перемешаются. Ответ — роли сервера по возрастанию `position` (сверху вниз), как в GET /arena/{hash_server}/role.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `role` | `body (multipart/form-data)` | Array of `string` | Yes | UUID ролей сверху вниз — все роли CUSTOM ниже твоей высшей, без пропусков, повторов и невалидных значений. |

### `DELETE` `/arena/{hash_server}/role/{hash_role}`
**Summary**: Удалить роль  
**Operation ID**: `41f0404dcbd4e2fd7a895620a970c674`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |

### `PATCH` `/arena/{hash_server}/role/{hash_role}`
**Summary**: Редактирование роли  
**Operation ID**: `8290c7f52b204be6e3f45969b34e893c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_role` | `path` | `string` | Yes | UUID роли |
| `name` | `body (multipart/form-data)` | `string` | No | Название роли, не более 255 байт — лимит считается в байтах, для кириллицы это фактически ~85 символов. Значение сверх лимита молча игнорируется: ответ — HTTP 200 без изменения имени. |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет роли (CSS), не более 50 байт; формат значения не валидируется. Сверх лимита — молча игнорируется (HTTP 200). |
| `mention` | `body (multipart/form-data)` | `string` | No | Имя для упоминания, не более 255 байт; `@` вырезается, пробелы заменяются на `_`, регистр нижний. Уникально в рамках сервера. Ошибка (занято, сверх лимита, роль MEMBER) — ARENA_0083. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание роли, не более 255 байт. Сверх лимита — молча игнорируется (HTTP 200). |
| `private` | `body (multipart/form-data)` | `boolean` | No | Приватная роль: видна только её участникам. |
| `show_separate` | `body (multipart/form-data)` | `boolean` | No | Показывать роль отдельным блоком в списке участников. |
| `allow_mention` | `body (multipart/form-data)` | `boolean` | No | Разрешить упоминание этой роли. |
| `position` | `body (multipart/form-data)` | `integer` | No | Позиция роли в списке. Совпавшая с существующей позиция отклоняется — ARENA_0165. |

### `PUT` `/arena/{hash_server}/role/{hash_role}` *(DEPRECATED)*
**Summary**: Редактировать роль  
**Operation ID**: `becc85fdfb3747045ba3a88c1c36ca6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_role` | `path` | `string` | Yes | UUID роли |
| `name` | `query` | `string` | No | Название роли, не более 255 байт — лимит считается в байтах, для кириллицы это фактически ~85 символов. Значение сверх лимита молча игнорируется: ответ — HTTP 200 без изменения имени. |
| `color` | `query` | `string` | No | Цвет роли (CSS), не более 50 байт; формат значения не валидируется. Сверх лимита — молча игнорируется (HTTP 200). |
| `mention` | `query` | `string` | No | Имя для упоминания, не более 255 байт; `@` вырезается, пробелы заменяются на `_`, регистр нижний. Уникально в рамках сервера. Ошибка (занято, сверх лимита, роль MEMBER) — ARENA_0083. |
| `description` | `query` | `string` | No | Описание роли, не более 255 байт. Сверх лимита — молча игнорируется (HTTP 200). |
| `private` | `query` | `boolean` | No | Приватная роль: видна только её участникам. Пустая строка (`""`, `null`) поле не меняет. |
| `show_separate` | `query` | `boolean` | No | Показывать роль отдельным блоком в списке участников. Пустая строка (`""`, `null`) поле не меняет. |

### `GET` `/arena/{hash_server}/role/{hash_role}/chat`
**Summary**: Список чатов  
**Operation ID**: `d74206fd486f717a69db99b7908b0c82`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |

### `DELETE` `/arena/{hash_server}/role/{hash_role}/chat/{hash_chat}`
**Summary**: Удалить чат  
**Operation ID**: `b6578ae3c382292b1596653905e1019a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/role/{hash_role}/chat/{hash_chat}`
**Summary**: Добавить чат  
**Operation ID**: `b148c32529a24c39cfdb1dac698d6533`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/role/{hash_role}/setting`
**Summary**: Редактировать настройки роли  
**Operation ID**: `08ed8d10ba7915b718741b41e2f71e3e`  

Без указания параметр будет проигнорирован

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `edit_invite` | `query` | `boolean` | No |  |
| `allow_invite` | `query` | `boolean` | No |  |
| `edit_avatar` | `query` | `boolean` | No |  |
| `administrator` | `query` | `boolean` | No |  |
| `view_channel` | `query` | `boolean` | No |  |
| `edit_channel` | `query` | `boolean` | No |  |
| `edit_role` | `query` | `boolean` | No |  |
| `edit_webhook` | `query` | `boolean` | No |  |
| `edit_server` | `query` | `boolean` | No |  |
| `manage_user` | `query` | `boolean` | No |  |
| `block_user` | `query` | `boolean` | No |  |
| `manage_tag` | `query` | `boolean` | No |  |
| `view_users` | `query` | `boolean` | No |  |
| `invite_users` | `query` | `boolean` | No |  |
| `calls_connect` | `query` | `boolean` | No |  |
| `calls_speak` | `query` | `boolean` | No |  |
| `calls_video` | `query` | `boolean` | No |  |
| `calls_reaction` | `query` | `boolean` | No |  |
| `calls_user_disable_microphone` | `query` | `boolean` | No |  |
| `calls_user_disable_audio` | `query` | `boolean` | No |  |
| `calls_user_move` | `query` | `boolean` | No |  |
| `message_in_thread` | `query` | `boolean` | No |  |
| `message_link` | `query` | `boolean` | No |  |
| `message_file` | `query` | `boolean` | No |  |
| `message_reaction` | `query` | `boolean` | No |  |
| `message_mention_all` | `query` | `boolean` | No |  |
| `message_edit` | `query` | `boolean` | No |  |
| `message_history` | `query` | `boolean` | No |  |
| `message_voice` | `query` | `boolean` | No |  |
| `message_gif_sticker` | `query` | `boolean` | No | Разрешает отправлять GIF и стикеры |
| `message_manage` | `query` | `boolean` | No |  |
| `message_send` | `query` | `boolean` | No |  |

### `POST` `/arena/{hash_server}/role/{hash_role}/user/{hash_user}/entry`
**Summary**: Добавить роль пользователя  
**Operation ID**: `f7c67f40962369919a5a735aeaeacedc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |

### `DELETE` `/arena/{hash_server}/role/{hash_role}/user/{hash_user}/exit`
**Summary**: Удалить роль пользователя  
**Operation ID**: `7184981d696e7400f83822e4f571887f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |

---

<a id="tag-arena-section"></a>
## Tag: Arena_Section

### `GET` `/arena/{hash_server}/section`
**Operation ID**: `f4b4cee25b3a21269a1e0f28b3d1e467`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/section`
**Summary**: Создать секцию  
**Operation ID**: `c8da75f501af7acba2ba92257521e153`  

Создаёт пользовательскую секцию (type=CUSTOM) на сервере и возвращает её объект. Секция — группировка чатов сервера в левом списке.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `title` | `query` | `string` | No | Название секции: не более 255 символов; значение длиннее не отклоняется — запрос завершается ошибкой сервера (500) вместо 4xx. Пустое значение сохраняется как пустая строка. |
| `position` | `query` | `number` | No | Позиция секции в списке: `0` — самая верхняя, не передано ⇒ 500; пустое или нечисловое значение приводится к `0`. Совпавшая с существующей позиция отклоняется — ARENA_0009. |
| `chat_type` | `query` | Array of `string` | No | Типы чатов, которые попадают в секцию. Список передаётся через запятую; количество элементов не ограничено. |
| `icon` | `query` | `string` | No | Иконка секции: не более 255 символов; значение длиннее не отклоняется — запрос завершается ошибкой сервера (500) вместо 4xx. |

### `DELETE` `/arena/{hash_server}/section/{hash_section}`
**Operation ID**: `527f2bf78f4daeb8a99f6cd5ef8c5926`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_section` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/section/{hash_section}`
**Summary**: Редактировать секцию  
**Operation ID**: `d68feba6b0f1160d5d9ef928f0a65b63`  

Меняет пользовательскую секцию: изменяются только переданные поля. Секция типа DEFAULT (служебная) не редактируется — ARENA_0007.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_section` | `path` | `string` | Yes | UUID секции |
| `title` | `query` | `string` | No | Название секции: не более 255 символов; значение длиннее не отклоняется — запрос завершается ошибкой сервера (500) вместо 4xx. Пустое значение очищает название. |
| `position` | `query` | `number` | No | Позиция секции в списке. Любая ошибка правки (секция не найдена, тип DEFAULT, дубль позиции) — обобщённая ARENA_0007. |
| `chat_type` | `query` | Array of `string` | No | Типы чатов, которые попадают в секцию. Список передаётся через запятую; количество элементов не ограничено. |
| `icon` | `query` | `string` | No | Иконка секции: не более 255 символов; значение длиннее не отклоняется — запрос завершается ошибкой сервера (500) вместо 4xx. |

---

<a id="tag-arena-settings"></a>
## Tag: Arena_Settings

### `PUT` `/arena/{hash_server}/settings/disable_profile_decorations`
**Summary**: Запретить оформление профилей на сервере  
**Operation ID**: `b29ef460573949a79171b7e1b23cb9d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `DELETE` `/arena/{hash_server}/settings/wallpaper`
**Summary**: Снять обои сервера (файл и пресет)  
**Operation ID**: `2941649399ecc92eefa17e63596505dd`  

Снимает активный файл и сбрасывает пресет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/settings/wallpaper`
**Summary**: Применить файл обоев сервера  
**Operation ID**: `be1d6cb8b427e5a8f31c39b4b5e64386`  

Применяет загруженный файл обоев ко всем чатам сервера. Файл должен быть загружен текущим пользователем

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/arena/{hash_server}/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев сервера  
**Operation ID**: `f18ef1c5bce4b83ed8582c20a5838d15`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PUT` `/arena/{hash_server}/unread_mode`
**Summary**: Режим счётчика непрочитанных на сервере: только упоминания или все сообщения  
**Operation ID**: `ed7b5b6acd5aaba13a520de407bf8033`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `mode` | `query` | `Ref: Types-Arena-User-UnreadMode` | Yes |  |

---

<a id="tag-arena-user"></a>
## Tag: Arena_User

### `PUT` `/arena/game-activity`
**Summary**: Изменить свою игровую активность  
**Operation ID**: `665658b75e93ac7fb1f4c9e3d2438d63`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `event` | `body (application/json)` | `string` | Yes |  |
| `session_id` | `body (application/json)` | `string` | Yes |  |
| `name` | `body (application/json)` | `string` | No | Обязательно для start |

### `DELETE` `/arena/game-activity/history/{session_id}`
**Summary**: Удалить одну завершённую сессию из собственной истории игр  
**Operation ID**: `dbb63c544ab2a37c928fd8b944069512`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `path` | `string` | Yes |  |

### `GET` `/arena/me/activity/calls`
**Summary**: Собственная история звонков и подключений к видеокомнатам  
**Operation ID**: `5df448cd3f8022126dd70b7d13f81d91`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `cursor` | `query` | `string` | No |  |

### `GET` `/arena/users/{hash_user}/game-activity`
**Summary**: Текущая игра и недавние игровые сессии пользователя  
**Operation ID**: `0e30bf009f3405241d6a03418905782b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_user` | `path` | `string` | Yes |  |
| `limit` | `query` | `integer` | No |  |
| `cursor` | `query` | `string` | No |  |

### `GET` `/arena/{hash_server}/game-activity/visibility`
**Summary**: Видимость своей игровой активности на сервере  
**Operation ID**: `8db8111b824491eb2f3c162254aa3ad9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/game-activity/visibility`
**Summary**: Изменить видимость своей игровой активности на сервере  
**Operation ID**: `08f94affac372e48ed494ac149ab2b4f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `visible` | `body (application/json)` | `boolean` | Yes |  |

### `GET` `/arena/{hash_server}/user`
**Summary**: Список пользователей сервера  
**Operation ID**: `964e8601921a51e7b7dd6c4cb358e530`  

Сортировка по дате входа на сервер

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Поиск по имени, нику на сервере, нику профиля или логину |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `include_total` | `query` | `boolean` | No | На первой странице возвращает объект items и total с итогом по текущим фильтрам. Для активных без фильтров используется счётчик арены. |
| `status` | `query` |  | No |  |
| `role` | `query` | Array of `string` | No | Hash ролей для фильтра |
| `exclude_role` | `query` | `string` | No | Исключить участников указанной роли |
| `order` | `query` | `string` | No |  |

### `POST` `/arena/{hash_server}/user/entry`
**Summary**: Войти на сервер  
**Operation ID**: `927401a51ef7facecfb4f5945a5d77ef`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `code` | `query` | `string` | No | Код приглашения из ссылки: 6 символов `[0-9A-Za-z]`, регистр значим. Формат в API не проверяется; несовпадение или истёкший код — ARENA_0035. Не более 255 символов. |
| `guest` | `query` | `boolean` | No | Войти как гость. Любое значение, кроме `true`/`1`, трактуется как `false`. |

### `DELETE` `/arena/{hash_server}/user/exit`
**Summary**: Выйти с сервера  
**Operation ID**: `b4e46d1b5f7a7519b65fb8faffc13268`  

Метод идемпотентен: если сервер не найден/удалён или пользователь в нём не состоит, результат успешный.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/user/prune`
**Summary**: Исключить подсчитанных неактивных участников сервера Arena  
**Operation ID**: `dd453894bbe6cc212130399a366bec9b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `days` | `body (application/json)` | `integer` | Yes |  |
| `include_roles` | `body (application/json)` | Array of `string` | No |  |
| `signature` | `body (application/json)` | `string` | Yes | Значение из предварительного подсчёта |

### `POST` `/arena/{hash_server}/user/prune/preview`
**Summary**: Подсчитать неактивных участников сервера Arena  
**Operation ID**: `f65a6a3fd71bfdd1325605827b21fa6c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `days` | `body (application/json)` | `integer` | Yes |  |
| `include_roles` | `body (application/json)` | Array of `string` | No |  |

### `POST` `/arena/{hash_server}/user/visit`
**Summary**: Отметить посещение сервера Arena  
**Operation ID**: `13e1c236a7362c2ee355682e8b0a0a6c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |

### `GET` `/arena/{hash_server}/user/{hash_user}` *(DEPRECATED)*
**Summary**: Информация о пользователи сервера  
**Operation ID**: `4f2c4e4d7420dec83eba6510d798ab14`  

Move to /user/{hash}

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/user/{hash_user}/accept`
**Summary**: Принять заявку на вход  
**Operation ID**: `6b1b1dcfe69e42c4cd70f2489bcc5b39`  

Принимает заявку пользователя на вход в сервер: пользователь становится участником сервера. Возвращает `true` при успехе.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_user` | `path` | `string` | Yes | UUID пользователя, чья заявка рассматривается |

### `DELETE` `/arena/{hash_server}/user/{hash_user}/banned`
**Summary**: Разблокировать пользователя  
**Operation ID**: `c341c0db55693cade3820811185c24c0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |

### `POST` `/arena/{hash_server}/user/{hash_user}/banned`
**Summary**: Заблокировать пользователя  
**Operation ID**: `f251ed9a1126db880e7e1b5154964c33`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No | Комментарий модератора к бану: сохраняется (усекается до 512 символов). Отдаётся только в списке участников (GET /arena/{hash_server}/user) модератору с правом block_user; забаненному участнику не возвращается нигде. Пустой не сохраняется. |

### `DELETE` `/arena/{hash_server}/user/{hash_user}/kick`
**Summary**: Выкинуть пользователя  
**Operation ID**: `c2a26ec36b56030b2a604b6e0065f1f8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |

### `PUT` `/arena/{hash_server}/user/{hash_user}/nickname`
**Summary**: Назначить новый ник пользователю на сервере  
**Operation ID**: `73030196848b2dddaced4a6e01fbf70e`  

Меняет ник на конкретном сервере

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_user` | `path` | `string` | Yes | UUID пользователя на сервере |
| `nickname` | `query` | `string` | No | Ник пользователя на сервере: не более 255 символов; значение длиннее не отклоняется — запрос завершается ошибкой сервера (500) вместо 4xx. Пустое значение сбрасывает ник. |

### `PUT` `/arena/{hash_server}/user/{hash_user}/reject`
**Summary**: Отклонить заявку на вход  
**Operation ID**: `d47f1a967dede8ffa0433387f756e008`  

Отклоняет заявку пользователя на вход в сервер. Возвращает `true` при успехе.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes | UUID сервера |
| `hash_user` | `path` | `string` | Yes | UUID пользователя, чья заявка рассматривается |

---

<a id="tag-assistant"></a>
## Tag: Assistant

### `POST` `/internal/assistant/bot-chat`
**Summary**: Чат человека с ботом-ассистентом: вернуть, создав при необходимости  
**Operation ID**: `3e1dc58248496ee67ac8ebfe8add5c98`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется. Тело: {"user_id": "<hash пользователя>"}; ответ: {"chat_id": "<hash чата>"}.

### `GET` `/internal/assistant/chat-history`
**Summary**: Лента чата для ассистента, с проверкой членства и границы истории  
**Operation ID**: `e39b5c8cf97184c64c666b0b15cf9bde`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_id` | `query` | `string` | Yes |  |
| `member` | `query` | `string` | Yes |  |
| `after_id` | `query` | `string` | No | hash сообщения — нижняя граница диапазона |
| `before_id` | `query` | `string` | No | hash сообщения — верхняя граница |
| `cursor` | `query` | `string` | No | продолжение выдачи из предыдущего ответа |

### `GET` `/internal/assistant/chats`
**Summary**: Чаты пользователя для ассистента  
**Operation ID**: `8abff247f53fcbc45677d080c747001c`  

Внутренняя ручка ассистента. Аутентификация — общий секрет в заголовке X-Assistant-Secret. Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `member` | `query` | `string` | Yes | hash пользователя |

### `GET` `/internal/assistant/chats/{hash}/admins`
**Summary**: Администраторы чата  
**Operation ID**: `38adbff9daa970daded83c542d9807e3`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | hash чата |

### `GET` `/internal/assistant/company-admins`
**Summary**: Администраторы рабочей области  
**Operation ID**: `b08566d5d9607c6f60212b404acc4633`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | Yes | идентификатор рабочей области |

### `GET` `/internal/assistant/enabled-users`
**Summary**: Активные сотрудники компании  
**Operation ID**: `a36e2e476a8254804146a2a0a574c0ec`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | Yes |  |

### `GET` `/internal/assistant/export`
**Summary**: Курсорная выгрузка переписки чата  
**Operation ID**: `27cd7de23023292b9555ccdb0602eb0e`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_id` | `query` | `string` | Yes |  |
| `cursor` | `query` | `string` | No |  |
| `after` | `query` | `integer` | No | unix-секунды, нижняя граница периода |
| `before` | `query` | `integer` | No | unix-секунды, верхняя граница (mode=backfill) |
| `since` | `query` | `integer` | No | unix-секунды по метке изменения (mode=incremental) |
| `mode` | `query` | `string` | No |  |

### `GET` `/internal/assistant/messages`
**Summary**: Сообщения по id для ассистента  
**Operation ID**: `393ab68acbf3b0d78be42ef79dc10c85`  

Полные сообщения по списку hash правами указанного человека

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | `string` | Yes | Список hash сообщений через запятую (порядок сохраняется) |
| `member` | `query` | `string` | Yes | Зритель: его правами считается доступ к каждому сообщению |

### `GET` `/internal/assistant/search-scope`
**Summary**: Область поиска: чаты и границы видимой истории  
**Operation ID**: `d030684882c678ca251ccc933b6bb33a`  

Внутренняя ручка ассистента (X-Assistant-Secret). Наружу не публикуется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `member` | `query` | `string` | Yes |  |

---

<a id="tag-auth"></a>
## Tag: Auth

### `GET` `/auth.list` *(DEPRECATED)*
**Summary**: List of active sessions  
**Operation ID**: `58cb8bfb1dd6495025e8efc3c301d1d8`  

### `DELETE` `/auth.revoke` *(DEPRECATED)*
**Summary**: Revoke authorization  
**Operation ID**: `11c974d8ac5adb3430d57ab0f3b22487`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes |  |

### `DELETE` `/auth.revokeAll` *(DEPRECATED)*
**Summary**: Revoke all authorization  
**Operation ID**: `59b622c84588ec6d27371d98c85448a6`  

---

<a id="tag-biz"></a>
## Tag: Biz

### `PUT` `/biz.blockUser`
**Summary**: Block | Unblock пользователя  
**Operation ID**: `21c129bf4829f2fe524c8f6e640fe8a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `ids` | `query` | Array of `string` | Yes | Список hash пользователей |
| `clear_data` | `query` | `boolean` | No | Параметр просто прокидывается в сокет пользователя |

### `POST` `/biz.delUser` *(DEPRECATED)*
**Summary**: Удаление пользователей  
**Operation ID**: `12ce9e4376ee0f54b1a0726392091a38`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | Array of `string` | Yes |  |

### `GET` `/biz.getUsers` *(DEPRECATED)*
**Operation ID**: `a231f285890d051c2d0c1a4aa61a509d`  

Список пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `search` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `order` | `query` | `string` | No |  |

### `GET` `/biz/invite/domain`
**Summary**: Список доменов которые могут делать автоинвайт при авторизации  
**Operation ID**: `42c4a2a7d308481a9abee02a2af0cbd8`  

### `POST` `/biz/invite/domain`
**Summary**: Добавить домен в список  
**Operation ID**: `ea4df2c8459b2a8d879f48c107c81afa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `domain` | `query` | `string` | No | example domain.com |
| `domains` | `query` | Array of `string` | No |  |

### `DELETE` `/biz/invite/domain/{hash}`
**Summary**: Удалить домен из списка  
**Operation ID**: `10420a27c2b47b158f88490504c45ee4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/biz/notify/new_user`
**Summary**: Кому отправлять оповещения о новом сотруднике  
**Operation ID**: `c3e827067ca01468cd416adc37656c59`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-Company-Notify-New-User` | Yes | Кому приходит оповещение о новом сотруднике |

---

<a id="tag-bookmark"></a>
## Tag: Bookmark

### `GET` `/bookmark` *(DEPRECATED)*
**Summary**: Парсим ссылку на иконку/наименование  
**Operation ID**: `80f9b5f11218cbf6119e520494b7e7ee`  

!Временный метод.<br>Парсит страницу по ссылке и возвращает `title`, `description`, `icon` и сам `url`. Обязательны схема и хост, при этом схема не ограничена `http`/`https`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `url` | `query` | `string` | Yes | Полный URL с протоколом: в нём должны различаться схема и хост, иначе `BOOKMARK_0017`; пустой — `BOOKMARK_0016`. Схема не ограничена `http`/`https`. Ограничений по длине нет: значение используется только для этого запроса и не сохраняется. |

### `POST` `/bookmark`
**Summary**: Добавление закладки  
**Operation ID**: `80b573bbb372e273e23775983a68f816`  

Создаёт закладку в чате и возвращает её объект. Все параметры передаются в query. Ссылка указывается либо через `url`, либо через `attachment_id`: оба сразу — `BOOKMARK_0023`, ни одного — `BOOKMARK_0015`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | UUID чата, в котором создаётся закладка. Чат должен быть доступен текущему пользователю и в нём должно быть разрешено писать сообщения. |
| `folder_id` | `query` | `string` | No | UUID папки в этом же чате. Закладка создаётся сразу в папке, включая событие chat-bookmark-add. Если не передан, создаётся отдельная закладка. |
| `title` | `query` | `string` | Yes | Наименование закладки: 1–4000 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Значение обрезается по краям, HTML-теги удаляются; пустым может быть только значение, ставшее пустым после такой обработки — `BOOKMARK_0002`. |
| `url` | `query` | `string` | No | Ссылка: до 4000 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Схема не проверяется: допустимы любые значения, включая `ftp://` и `mailto:`. Указывается либо `url`, либо `attachment_id`. |
| `sort` | `query` | `number` | No | Позиция сортировки закладок в чате. Не передано или 0 — берётся максимум по чату плюс 1, а если закладок нет — 500. |
| `icon` | `query` | `string` | No | Иконка сайта в base64. Ограничений по длине нет. |
| `attachment_id` | `query` | `string` | No | UUID вложенного файла вместо ссылки. Файл должен относиться к сообщениям этого чата, иначе `BOOKMARK_0003`. |

### `GET` `/bookmark/chat/{hash}`
**Summary**: Список по чату  
**Operation ID**: `2e403ba7fa15e8e12f7cb4cd3231d9c5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/bookmark/{hash}`
**Summary**: Удаление закладки  
**Operation ID**: `ba78ab57606a838c24c1031feeeaec73`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/bookmark/{hash}/folder`
**Summary**: Назначение папки для закладки  
**Operation ID**: `74c7fc606c6234f7f305c4e57ea71ff7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `folder_id` | `query` | `string` | No | Если параметр пустой, то произойдет отвязка от папки |

### `PUT` `/bookmark/{hash}/icon`
**Summary**: Назначение нового icon  
**Operation ID**: `15fd1f5b8d06e61e3e572a485ef6d058`  

Меняет иконку закладки и возвращает `true`. При успехе участникам чата рассылается событие `chat_bookmark_change_icon`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID закладки. |
| `icon` | `body (multipart/form-data)` | `string` | Yes | Иконка сайта в base64. Ограничений по длине нет. Параметр обязан присутствовать в запросе, но пустая строка допустима и очищает иконку; отсутствующий параметр даёт 400 без `errCode` (`errMsg: not found icon`). |

### `PUT` `/bookmark/{hash}/sort`
**Summary**: Сортировка  
**Operation ID**: `b5fdf9779de36c47eb49d990912b599c`  

Меняет позицию закладки в списке и возвращает `true`. При успехе участникам чата рассылается событие `chat_bookmark_change_sort`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID закладки. |
| `sort` | `query` | `number` | No | Новая позиция сортировки закладки в чате. Ограничений по значению нет. Не передано или 0 — сохраняется 500. |

### `PUT` `/bookmark/{hash}/title`
**Summary**: Назначение нового заголовка закладки  
**Operation ID**: `83970de793aecdf328d67c557990daae`  

Меняет заголовок закладки и возвращает `true`. Все параметры передаются в query. При успехе участникам чата рассылается событие `chat_bookmark_change_name`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID закладки. |
| `title` | `query` | `string` | Yes | Новый заголовок закладки: 1–4000 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Значение обрезается по краям, HTML-теги удаляются; пустое значение запрещено — `BOOKMARK_0012`. |

### `PUT` `/bookmark/{hash}/url`
**Summary**: Назначение нового url  
**Operation ID**: `a4eb326fe94022910fe9a774d5c82cb1`  

Меняет ссылку закладки и возвращает `true`. Все параметры передаются в query. При успехе участникам чата рассылается событие `chat_bookmark_change_url`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID закладки. |
| `url` | `query` | `string` | Yes | Новая ссылка закладки: до 4000 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Схема не проверяется, допустимы любые значения. Пустое значение отклоняется ответом 400 без `errCode` (`errMsg: not found url`). |

---

<a id="tag-bridge"></a>
## Tag: Bridge

### `GET` `/bridge/telegram/chats`
**Summary**: Чаты TG-привязки  
**Operation ID**: `f730ee9d29aa67dcbc5be9a89d7a4d3a`  

Диалоги Telegram-аккаунта моста с флагом синхронизации

### `POST` `/bridge/telegram/sync`
**Summary**: Синхронизация чата TG  
**Operation ID**: `6797a5f4c4dbcb880435efc8b46ed4c8`  

Включает или выключает зеркалирование диалога Telegram в Лезну

---

<a id="tag-chat"></a>
## Tag: Chat

### `POST` `/chat`
**Summary**: Создание чата/канала/треда  
**Operation ID**: `d0afe26060bc1e6077cc2bb944bf4858`  

Создаёт чат, канал или тред и возвращает `hash` нового чата. Для `type=thread` родитель указывается одним из `work_id`/`message_hash`. Ограничения ниже — фактическое поведение: если для поля лимит не указан, значение молча приводится или обрезается.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование. Не более 2000 символов; значение длиннее не отклоняется, но сохраняется усечённым до 2000. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание. Не более 1000 символов; значение длиннее не отклоняется, но сохраняется усечённым до 1000. |
| `type` | `body (multipart/form-data)` | `string` | No | Тип чата. Этим методом создаются только `group`, `channel`, `thread`, `forum_public`, `forum_private`: пустое или любое другое значение — `CHAT_0009`. Регистр не важен. |
| `section_id` | `body (multipart/form-data)` | `string` | No | UUID секции. Некорректный UUID трактуется как «не передано» и молча игнорируется, ошибки нет. |
| `work_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор работы: создаёт тред этой работы. Для `type=thread` обязателен хотя бы один из `work_id`/`message_hash`, иначе `CHAT_0132`. |
| `message_hash` | `body (multipart/form-data)` | `string` | No | UUID сообщения-родителя: создаёт тред этого сообщения. Для `type=thread` обязателен хотя бы один из `work_id`/`message_hash`, иначе `CHAT_0132`; нет доступа к сообщению — `CHAT_0133`. |
| `watcher` | `body (multipart/form-data)` | Array of `string` | No | UUID пользователей, которых подписать на тред (только для `type=thread`). Невалидные UUID молча отбрасываются. |
| `is_voice` | `body (multipart/form-data)` | `boolean` | No | Создать голосовую комнату. Для `forum_public`/`forum_private` значение молча сбрасывается в `false`. |
| `arena_id` | `body (multipart/form-data)` | `string` | No | UUID сервера Arena. Некорректный UUID трактуется как «не передано» и молча игнорируется. |
| `is_company` | `body (multipart/form-data)` | `boolean` | No | Сделать канал доступным суперорг (только `type=channel`). В связке с `company_id` требует роли OWNER/ADMIN, иначе `CHAT_0179`. |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Создание канала в чужой области: только `type=channel` и `is_company=true` и роль OWNER/ADMIN в этой компании, иначе `CHAT_0179`. Без него — компания текущего пользователя. |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | UUID аватара (идентификатор загруженного файла). Некорректный UUID молча игнорируется. |

### `PUT` `/chat.disableTab`
**Summary**: Выключить вкладку  
**Operation ID**: `ada6be58a6d5bd3ab3152c0345013751`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `name` | `body (multipart/form-data)` | `string` | Yes | Наименование |

### `PUT` `/chat.enableTab`
**Summary**: Включить вкладку  
**Operation ID**: `42deade770aa2a760aa60e9cbf1d6061`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_id` | `query` | `integer` | No | Идентификатор чата |
| `hash` | `query` | `string` | No | Идентификатор чата |
| `name` | `query` | `string` | Yes |  |

### `PUT` `/chat.setDefaultTab`
**Summary**: Установить вкладку по умолчанию  
**Operation ID**: `796d1d9a3ec54765a872a6f15fba8dd5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_id` | `query` | `integer` | No | Идентификатор чата |
| `hash` | `query` | `string` | No | Идентификатор чата |
| `name` | `query` | `string` | Yes |  |

### `GET` `/chat/activity` *(DEPRECATED)*
**Summary**: Панель активности  
**Operation ID**: `a3a2173fc9bbd6dd84f36c8773f8917b`  

#activity

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Chat-Activity-Type` | Yes | Тип выбираемых данных |
| `unread` | `query` | `boolean` | No | Только без прочитки (при false возвращает все) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/chat/allow_invite`
**Summary**: Список чатов куда можно пригласить(или нет)  
**Operation ID**: `3e94ecc7d96bf92a0bf935b9444778f7`  

В ответ придет hash чата и поле add. Поле add=true если пользователь админ/овнер чата или у чата стоит настройка user_add_user=true

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `s` | `query` | `string` | No | Поиск по названию канала (подстрока, регистронезависимо) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `GET` `/chat/channel/info`
**Summary**: Получить информацию о канале перед тем как выполнить вход  
**Operation ID**: `88be93e7a7d2a7f3c7daa4cc411bdeca`  

#channel #link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Хэш |
| `link` | `query` | `string` | No | Остальная ссылка |
| `short_link` | `query` | `string` | No | Индивидуальная ссылка |

### `GET` `/chat/channel/list`
**Summary**: Список каналов: открытые каналы воркспейса и закрытые каналы пользователя  
**Operation ID**: `31fe38a1b6f31e15ee0f5b798574f36a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 500 |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `company_id` | `query` | `integer` | No |  |
| `type` | `query` | `string` | No | По умолчанию ACTIVE; закрытые каналы пользователя возвращаются в обоих режимах |
| `only_my` | `query` | `boolean` | No | Участник чатов |

### `GET` `/chat/channel/list/count` *(DEPRECATED)*
**Summary**: Кол-во доступных каналов  
**Operation ID**: `c22b14dffa9dce81c0cbe643989d6c9c`  

#channel

### `GET` `/chat/conversation`
**Summary**: Получение чата с типом беседа  
**Operation ID**: `5f989f268650ce7edd0a8e73dd3c892b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `users` | `query` | Array of `string` | Yes | Список пользователей (uuid) |

### `POST` `/chat/conversation`
**Summary**: Создание чата с типом беседа  
**Operation ID**: `32118447cce50e5f14abcdf7d2d6f1be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `users` | `query` | Array of `string` | Yes | Список пользователей (uuid) |
| `section_id` | `query` | `string` | No | Идентификатор раздела |

### `GET` `/chat/count/unread`
**Summary**: Каунтеры новых сообщений по чатам  
**Operation ID**: `66542fcb1b6589c43662772ece9babf9`  

Без указания hash возвращает данные по всем чатам где состоит пользователь

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Идентификаторы чатов |
| `scope` | `query` | `string` | No | direct — без каналов серверов Arena (их отдаёт /chat/read_states), кроме родителей непрочитанных тредов (count_unread_thread) и каналов с непрочитанными реакциями; каналы серверов, где вы гость, не отдаются. Учитывается только при включённом CHAT_READ_STATES, иначе игнорируется (BE-155) |
| `full` | `query` | `boolean` | No | Вернуть счётчики + метки (last_read_at_ms, others_read_at_ms, last_received_at_ms, last_message_at, hidden_at) по всем видимым чатам, а не только по непрочитанным. last_message_at — дата последнего неудалённого сообщения |

### `GET` `/chat/draft`
**Summary**: Список всех черновиков по всем чатам где пользователь участник  
**Operation ID**: `2e71cd6ce30e9510ac15523967513f6f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды (вернет все записи которые обновились от данной метки) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `paginate` | `query` | `boolean` | No | При true возвращает объект с общим числом черновиков. По умолчанию возвращается массив черновиков. |

### `GET` `/chat/get`
**Summary**: Список чатов / Синхронизация списка  
**Operation ID**: `a12f3c1bf15906da6ed475e620a64697`  

Если нет параметра date, то все данные будут приходить в created

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `only_thread` | `query` | `boolean` | No | Вернуть только треды |
| `date` | `query` | `integer` | No | Метка UTC секунды (от который выбрать чаты: создание/изменение/удаление) |
| `is_archive` | `query` | `boolean` | No | Вернуть только архивные |
| `is_private` | `query` | `boolean` | No | Вернуть только приватные |
| `arena_id` | `query` | `string` | No | Идентификатор сервера Arena |
| `is_hidden` | `query` | `boolean` | No | Вернуть скрытые (only thread) |
| `offset` | `query` | `integer` | No |  (only thread) |
| `limit` | `query` | `integer` | No | Max 100 (only thread) |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `light` | `query` | `boolean` | No | Лёгкий формат: для лички не отдаётся settings, а поле draft не считается (признак черновика — в is_draft, тело — из /drafts) |
| `no_counters` | `query` | `boolean` | No | Не считать count_unread/count_unread_alpha/reactions в списке (вернутся 0/null). Бейджи брать из /chat/counters. Резко ускоряет первичную загрузку. |
| `paginate` | `query` | `boolean` | No | Пагинация основного списка (только первичная загрузка без date). Использует limit/offset, сортировка по last_message_at DESC. В ответе response.more=true, если есть ещё страницы — грузить фоном, увеличивая offset. Если параметр не передан — поведение задаётся env CHAT_GET_DEFAULT_PAGINATE (по умолчанию выкл = весь список, совместимость). paginate=0 принудительно отключает. |
| `message_direct_only` | `query` | `boolean` | No | Превью последнего сообщения (message) считать только для личных чатов (личка/беседа/локальный); каналам придёт null. Режим "Секции", где превью каналов не нужно: ответ отдаётся быстрее, лички при этом приходят с превью (без дедупа с /chat/get/direct). |
| `no_draft` | `query` | `boolean` | No | Не считать поле draft (вернётся null). На `is_draft` не влияет: оно отдаётся всегда. Тело черновика брать из `/drafts`. |

### `GET` `/chat/get/direct`
**Summary**: Список чатов Директ (Приватные чаты/Локальный чат/Беседы) / Синхронизация списка  
**Operation ID**: `599a6e01e6e909e174fb863395531560`  

#get #direct Если нет параметра date, то все данные будут приходить в объект created

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды (от который выбрать чаты: создание/изменение/удаление) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `no_message` | `query` | `boolean` | No | Не отдавать превью последнего сообщения (message). По умолчанию отдаётся. |

### `GET` `/chat/get/topic` *(DEPRECATED)*
**Summary**: Список топиков / Синхронизация списка топиков  
**Operation ID**: `49af8b80e8451802b3613c74c613b6ba`  

#get #thread #topic  Только треды по сообщениям где пользователь участник(вотчер). Заменён на /threads

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `POST` `/chat/hidden`
**Summary**: Скрыть чаты  
**Operation ID**: `2b459a1639c6a3deb36187334cd1ff07`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hashes` | `body (multipart/form-data)` | Array of `string` | Yes | Список чатов |

### `GET` `/chat/info`
**Summary**: Статичная инфа о чате (CHAT_INFO)  
**Operation ID**: `811295365f2de503faec2558ba8f8bb6`  

Статичная информация о чате + settings (кэшируемая). Не содержит счётчиков непрочитанного/реакций/меток — их брать из /chat/counters и списка. Поле counters — сколько в чате сообщений, фото, видео, голосовых, документов, аудио и ссылок (messages, photo, video, voice, documents, audio, links) в окне видимости участника, без удалённых; видеосообщения-кружки (CLIP) в video не учитываются; у не-участника поля нет. Кэшируется отдельно от остального ответа (CHAT_INFO_COUNTERS_TTL_SECONDS, по умолчанию 300) и сбрасывается при отправке, правке и удалении сообщения. Для КАНАЛОВ (channel/channel_public) ответ обезличен и общий на всех: без role/notification (они в списке чатов и в chat-* событиях) и без channel_type (тип канала определяется по type), а settings.write_message — настройка чата, а не персональное право (клиент считает своё право сам из write_message_who + who_write_message_in_channel + своей роли). Такой ответ отдаётся с ETag и Cache-Control: private, no-cache — повторный запрос с If-None-Match получает 304 без тела, права при этом проверяются каждый раз. Диалоги/группы/треды идут персональным путём с Cache-Control: no-store, их контракт прежний. Отключается CHAT_INFO_SHARED=0 / CHAT_INFO_HTTP_REVALIDATE=0.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes | Идентификатор чата |

### `GET` `/chat/last_messages`
**Summary**: Последние сообщения по чатам (батч)  
**Operation ID**: `82cbcd1e512ca5eba8d21b8a59f98d40`  

Последнее сообщение каждого чата пользователя одним батчем. Позволяет держать список чатов в кэше без превью, а превью догружать отдельно (как счётчики). Ответ — объект { "<hash>": Message|null }, время последнего сообщения — created_at_ms блока message. С date=<метка> вернёт только чаты, где последнее сообщение изменилось (дельта), включая удаления.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Ограничить конкретными чатами (иначе — по всем видимым) |
| `date` | `query` | `integer` | No | Дельта: last_message_at >= метки (UTC, сек) либо удаление сообщения после метки |

### `GET` `/chat/link/check`
**Summary**: Проверка доступности индивидуальной ссылки  
**Operation ID**: `ffe31e7bf604fd2ef50b971520d6437f`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `query` | `string` | Yes |  |

### `GET` `/chat/list/count`
**Operation ID**: `0cfbe76ba252d46ccd45b3483951fe3f`  

Колличиство чатов где ты участник

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `is_archive` | `query` | `boolean` | No | Вернуть только архивные чаты |

### `GET` `/chat/list/static`
**Summary**: Список чатов (статика)  
**Operation ID**: `3cecfa24344bc28af980199fb7b04d22`  

Список чатов, только СТАТИКА: без счётчиков/реакций/меток и без последнего сообщения — они не считаются, ответ легче. Признак черновика (is_draft) отдаётся, тело черновика — из /chat/{hash}/draft. Счётчики+метки брать из /chat/counters?full=1, последнее сообщение — из /chat/last_messages. ВСЕГДА возвращает полный список (без пагинации) — для корректной раскладки по папкам/секциям/сортировке. Поддерживает фильтры (arena_id/is_private/is_archive) и дельту (date). Эквивалент /chat/get?light=1&no_counters=1&no_message=1.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Идентификатор арены |
| `is_private` | `query` | `boolean` | No | Только личка/беседы |
| `is_archive` | `query` | `boolean` | No | Только архивные |
| `date` | `query` | `integer` | No | Дельта: вернуть только изменившиеся с указанной метки |

### `GET` `/chat/popular`
**Summary**: Популярные чаты  
**Operation ID**: `7516c705d515802740f8d8f534268fb5`  

#popular

### `GET` `/chat/read_states`
**Summary**: Состояние прочтения каналов серверов: метка, упоминания, число в режиме «все сообщения»  
**Operation ID**: `7d28299b1a6edabf7ea392fa383fdc13`  

Полный ответ без date, дельта с date (метка из прошлого ответа, мс). count_unread приходит только у каналов сервера в режиме ALL, 100 = «99+». last_read_num — номер сообщения ленты (num), по который прочитано, не убывает; непрочитанные = last_message_num − last_read_num. servers — режим счётчика по серверам (без hash). За флагом CHAT_READ_STATES.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Дельта: метка date из прошлого ответа (мс) |
| `hash` | `query` | Array of `string` | No | Ограничить каналами (через запятую, до 100) |

### `POST` `/chat/request`
**Summary**: Запрос на вход / вход  
**Operation ID**: `bc2389d00e7bbfe45a83d166bf51f51a`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Хэш |
| `link` | `query` | `string` | No | Остальная ссылка |
| `short_link` | `query` | `string` | No | Индивидуальная ссылка |
| `answer` | `query` | `string` | No | Ответ на вопрос |

### `DELETE` `/chat/request/{hash}`
**Summary**: Отклонить вход пользователя  
**Operation ID**: `beefa74572a25c09a3325960374daa37`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/request/{hash}`
**Summary**: Подтвердить вход пользователя  
**Operation ID**: `4882319790f1d2b7b58d6a035fef4bee`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/unhidden`
**Summary**: Отобразить чаты  
**Operation ID**: `c4f05aa666a8f9bc789adbb9121b649d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hashes` | `body (multipart/form-data)` | Array of `string` | Yes | Список чатов |

### `GET` `/chat/unread`
**Operation ID**: `7c858aabbcb6fd37e379eccd2693ba0b`  

Список непрочитанных в чате/треде

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Идентификатор чата\треда |
| `message_hash` | `query` | `string` | No | Идентификатор сообщения на которое создан тред |
| `message_subject_hash` | `query` | `string` | No | Идентификатор чата сообщения на которое создан тред |
| `work_item_id` | `query` | `integer` | No | Идентификатор задачи на которую создан тред |

### `GET` `/chat/{hash}`
**Summary**: Subject information  
**Operation ID**: `8d0be51f3ac4829cd80199dc79ac616a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |

### `PATCH` `/chat/{hash}`
**Summary**: Редактирование чата  
**Operation ID**: `de52ba0cc014c03957d0a1d47377551b`  

Частичное редактирование чата: изменяются только переданные поля, отсутствующие (или `null`) остаются без изменений. Если не передано ни одного из `title`/`description`/`hidden_after` — `CHAT_0158`. Возвращает объект чата.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID чата. Доступ нужен на правах владельца или администратора чата, иначе `CHAT_0151`. |
| `title` | `body (multipart/form-data)` | `string` | No | Название. Пробельные последовательности схлопываются в один пробел, пробелы по краям снимаются. Не более 2000 символов; значение длиннее не отклоняется, но целиком не сохраняется. Запись запрещена, если у чата отключена настройка `change_title` — `CHAT_0155`. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание. Не более 1000 символов; значение длиннее не отклоняется, но целиком не сохраняется. Запись запрещена, если у чата отключена настройка `change_description` — `CHAT_0156`. |
| `hidden_after` | `body (multipart/form-data)` | `string` | No | Скрывать чат после N секунд неактивности (отсчёт от даты создания или последнего сообщения). Значение — имя из фиксированного списка, регистр не важен; неизвестное — `CHAT_0159`. Пустое значение снимает скрытие. |

### `PUT` `/chat/{hash}` *(DEPRECATED)*
**Summary**: Редактирование чата/канала  
**Operation ID**: `154817485556201e69739523989487e9`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Числовой идентификатор чата — альтернатива `hash`. Если не передано ни `id`, ни `hash`, запрос отклоняется. Некорректное значение трактуется как `0`. |
| `hash` | `path` | `string` | Yes | UUID чата. Используется, если не передан `id`. |
| `title` | `query` | `string` | No | Новое название. Пустая строка и `null` игнорируются, пробельные последовательности схлопываются в один пробел. Не более 2000 символов; значение длиннее не отклоняется, но целиком не сохраняется. Если у чата отключена настройка `change_title`, значение молча не применяется. |
| `description` | `query` | `string` | No | Описание. Пустая строка и `null` игнорируются. Не более 1000 символов; значение длиннее не отклоняется, но целиком не сохраняется. Если у чата отключена настройка `change_description`, значение молча не применяется. |

### `GET` `/chat/{hash}/active_tab`
**Summary**: Список активных табов и приложений  
**Operation ID**: `a373b902d7e16bb7fa1bf1e90938100c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/{hash}/activity` *(DEPRECATED)*
**Summary**: Start typing/record  
**Operation ID**: `4ea75cd82fc962cfff5bbf207d2c68d7`  

В ответ придет событие activity-start при завершении activity-end

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_record` | `query` | `boolean` | No | Запись аудио |

### `PUT` `/chat/{hash}/add_user_all/disable` *(DEPRECATED)*
**Summary**: Возможность любому добавлять пользователей в чат  
**Operation ID**: `5f6e7c7955cca13a911ba0952a1d60a6`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/add_user_all/enable` *(DEPRECATED)*
**Summary**: Возможность любому добавлять пользователей в чат  
**Operation ID**: `9cb68bcab95cd0329aef19eafd19771a`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/administrator/change`
**Summary**: Назначить/снять права администратора  
**Operation ID**: `ad84382b82b3bc910e03830df3b01143`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `users` | `query` | Array of `string` | Yes |  |

### `DELETE` `/chat/{hash}/archive`
**Summary**: Достать из архива  
**Operation ID**: `37c5b1b11fc22e03203deecf7040261e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `POST` `/chat/{hash}/archive`
**Summary**: Отправить в архив  
**Operation ID**: `2090f7f990a7495826b6c61ec8531c15`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `GET` `/chat/{hash}/attachments`
**Summary**: Список файлов  
**Operation ID**: `4b4fe77e0b843e1d7578b819de651fd7`  

Два режима. Лента (без offset и sort): порции от новых к старым, якорь — before/after (id сообщения, само не включается); без якоря — самые новые. Файлы одного сообщения на порции не рвутся, поэтому порция может быть чуть меньше limit. Старый режим (offset и/или sort) — постранично, как раньше. Вложения видеосообщений-кружков (тип сообщения CLIP) не возвращаются ни в одном режиме и не учитываются в count: кружок — сообщение, а не файл чата.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |
| `before` | `query` | `integer` | No | Файлы из сообщений старше этого (id сообщения, само не включается). Не сочетается с after, offset, sort |
| `after` | `query` | `integer` | No | Файлы из сообщений новее этого (id сообщения, само не включается). Не сочетается с before, offset, sort |
| `sort` | `query` | `Ref: Types-File-Sort` | No |  |
| `type` | `query` | Array of `Ref: Types-File-Type` | No |  |
| `order` | `query` | `string` | No |  |

### `DELETE` `/chat/{hash}/avatar`
**Summary**: Удалить аватарку у чата  
**Operation ID**: `1d369b2b65bbb95e1731c15c4f99f155`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `POST` `/chat/{hash}/avatar/{avatar_hash}`
**Summary**: Добавить аватарку в чат  
**Operation ID**: `c317a5ea007496d00b8f530c03d5297a`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `avatar_hash` | `path` | `string` | Yes | Идентификатор аватарки |

### `PUT` `/chat/{hash}/change/channel_or_group`
**Summary**: Поменять канал в группу и наоборот  
**Operation ID**: `7eae0735f1a1ac3fada9443b94744a2c`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `PUT` `/chat/{hash}/change/conversation_to_group`
**Summary**: Конвертировать беседу в группу  
**Operation ID**: `d8d4d02a7d44546bfaca09a9b76d12db`  

Конвертирует беседу (`type=conversation`) в группу: меняет тип чата, привязывает его к компании текущего пользователя и назначает его владельца администратором и владельцем чата. Остальные участники теряют администратора. Возвращает `true`, изменения рассылаются событием `subjectEdit`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID беседы. Пустой — `CHAT_0095`; нет доступа — `CHAT_0096`; чат удалён — `CHAT_0201`; чат не является беседой — `CHAT_0097`; для арены метод недоступен — `CHAT_0144`. |
| `title` | `query` | `string` | No | Новое название группы. Не более 2000 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пробелы не нормализуются — название сохраняется как передано. Пустое или непереданное название оставляет прежнее. |

### `PUT` `/chat/{hash}/change/forum/public_or_private`
**Summary**: Поменять чат типа forum на public или private  
**Operation ID**: `9477dd0075b680a97a0acd20d514c726`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/change/notification`
**Summary**: Изменение настроек оповещения в чате|треде  
**Operation ID**: `99ba45edbecd11e593bc3f21e12778b2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `type` | `query` | `Ref: Types-Chat-Notification-Type` | Yes | Тип оповещения |

### `PUT` `/chat/{hash}/change/sound`
**Summary**: Назначаем звук оповещение для чата  
**Operation ID**: `427ed09aac47ae9e50803e6bab7250b3`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sound` | `query` | `Ref: Types-Chat-Notification-Sound` | Yes | Наименование звука |

### `GET` `/chat/{hash}/count/pin/message`
**Operation ID**: `25ac92d38cf2fbe820d73133bfeb3d51`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/delete`
**Summary**: Удалить канал/группу  
**Operation ID**: `6c3871e13cc6c07437584f7431042441`  

Событие chat-deleted в канал chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `PUT` `/chat/{hash}/description` *(DEPRECATED)*
**Operation ID**: `beefee76cc35c059c4344fdebb209c69`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `description` | `query` | `string` | No |  |

### `DELETE` `/chat/{hash}/draft`
**Operation ID**: `d659885e980a417453a97c045ce6f5d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/chat/{hash}/draft`
**Summary**: Get draft message in subject  
**Operation ID**: `0afdbc979e67c5e4c911a71e7fd8b9ff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/draft`
**Summary**: Set draft message and file in subject  
**Operation ID**: `b67764f033c489d1b1507c696dbc3c6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `query` | `string` | No |  |
| `links` | `query` | Array of `string` | No |  |
| `requestID` | `query` | `string` | No | Переменная просто для пробрасывания в сокет |
| `attachments` | `query` | Array of `string` | No |  |

### `PUT` `/chat/{hash}/event/end`
**Summary**: Finished event user  
**Operation ID**: `ca441c016fdb857ce179ba8a184c7790`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `PUT` `/chat/{hash}/event/start`
**Summary**: Start event user  
**Operation ID**: `74cebe04905588ab711e343a3744486c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `event` | `query` | `Ref: Types-Chat-User-Event` | Yes | Тип события |

### `GET` `/chat/{hash}/export`
**Summary**: Выгрузить чат в файл  
**Operation ID**: `4429f28cd6da7168d37d697479f79d40`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `from_date` | `query` | `integer` | No |  |
| `to_date` | `query` | `integer` | No |  |

### `GET` `/chat/{hash}/go_date`
**Operation ID**: `1b77732204f380c6bce1db94f8729e29`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `date` | `query` | `integer` | Yes | Timestamp UTC-0 |

### `POST` `/chat/{hash}/hidden`
**Summary**: Скрыть чат  
**Operation ID**: `3c7469e92ed948d1f5c3e2bc86719995`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/history`
**Summary**: Очистить историю по чату  
**Operation ID**: `71c7f6fb65c31565c5ee575d129b649f`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/history/disable` *(DEPRECATED)*
**Summary**: Выключить отображении истории, сообщения будут доступны от даты входа в чат  
**Operation ID**: `550dd722629c633bea2a0a63f8e22764`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/history/enable` *(DEPRECATED)*
**Summary**: Включить отображение истории, будут доступны все сообщения от даты создания  
**Operation ID**: `00fe278856a5e2bb1cdf321bddc66eff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/link`
**Summary**: Удалить индивидуальную ссылку на чат  
**Operation ID**: `c9924b05f64a8b4d0bc2e4e1acfd9b4c`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/{hash}/link`
**Summary**: Назначить индивидуальную ссылку чату  
**Operation ID**: `e3a28d0c5573e675f518d325b4a72aee`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `link` | `query` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/link_other`
**Summary**: Удалить остальную ссылку  
**Operation ID**: `194d1b827c4f06b6bf037bfe346972fb`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `link` | `query` | `string` | Yes |  |

### `GET` `/chat/{hash}/link_other`
**Summary**: Получить список всех остальных ссылок  
**Operation ID**: `903f0cf1687faa7505b1b86ab89a36d7`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/{hash}/link_other`
**Summary**: Сгенерировать новую остальную ссылку  
**Operation ID**: `45d4208584f5c835b386f0f6904bfa20`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/links`
**Summary**: Список ссылок  
**Operation ID**: `f19352c2bc05bae695c660ae98fff415`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |
| `sort` | `query` | `Ref: Types-Link-Sort` | No |  |
| `order` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/mention`
**Summary**: Доступные упоминания  
**Operation ID**: `23925e90f2b9d2103a38b31353ac47af`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `PUT` `/chat/{hash}/notification` *(DEPRECATED)*
**Summary**: Enable / Disable Popup Alerts  
**Operation ID**: `15087723d368ada4e68779d66847b7c5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `enabled` | `query` | `boolean` | Yes |  |

### `DELETE` `/chat/{hash}/out`
**Summary**: Выход из чата  
**Operation ID**: `d42476472d2679389317e13932ebd7a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/{hash}/owner`
**Summary**: Назначить владельца канала  
**Operation ID**: `244975473a5f19f806904c695a083b08`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user` | `query` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/pin`
**Operation ID**: `378d152c43021dd7ec03c1f6321a58a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `POST` `/chat/{hash}/pin`
**Operation ID**: `e367acb1e35bb25f04260b40e96ea9f5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `PUT` `/chat/{hash}/position`
**Summary**: Изменить позицию чата. для общих секций  
**Operation ID**: `2a76e1d2dda8329db34c2b025d54d95b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `value` | `query` | `number` | Yes |  |

### `PUT` `/chat/{hash}/reaction/allowed`
**Summary**: Установить список разрешенных реакций  
**Operation ID**: `a5e9103570c5fa376df96d1bff9d47dd`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `values` | `query` | Array of `string` | No | Список реакций |

### `PUT` `/chat/{hash}/reaction/forbidden`
**Summary**: Установить список запрещенных реакций  
**Operation ID**: `321968754894ee3a926823c76a358255`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `values` | `query` | Array of `string` | No | Список реакций |

### `GET` `/chat/{hash}/request`
**Summary**: Список запросов на вход  
**Operation ID**: `12ff3ecb29981fd53b45ea17c4cf7ac0`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/section/{section_hash}`
**Summary**: Назначить секцию чату (Публичную)  
**Operation ID**: `13b691a2227d9a8529f87aae350b6f2d`  

Назначает только секцию компании или арены

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `section_hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/settings`
**Summary**: Установить настройки  
**Operation ID**: `f6ca38e06d21b139b39c679305d53492`  

Если параметр не передавать он будет проигнорирован

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `view_history` | `query` | `boolean` | No | Видеть полную историю чата |
| `user_add_user` | `query` | `boolean` | No | Возможность добавлять участников из своей рабочей области |
| `user_add_other_user` | `query` | `boolean` | No | Возможность добавлять участников из чужой рабочей области |
| `message_copy_forward_download` | `query` | `boolean` | No | Копировать, сохранять и пересылать данные |
| `create_call` | `query` | `boolean` | No | Возможность совершить звонок |
| `edit_message` | `query` | `boolean` | No | Редактировать отправленные сообщения |
| `write_message` | `query` | `boolean` | No | Могут писать в этом чате (ВСЕ участники включая админов) |
| `write_message_who` | `query` | `Ref: Types-Chat-Settings-WriteMessageWho` | No | Кто может писать сообщения |
| `write_message_thread` | `query` | `boolean` | No | Могут писать комментарии в этом чате (ВСЕ участники включая админов) |
| `write_message_thread_who` | `query` | `Ref: Types-Chat-Settings-WriteMessageThreadWho` | No | Кто может писать комментарии |
| `alpha_message` | `query` | `boolean` | No | Возможность использовать альфу в сообщениях |
| `add_reaction` | `query` | `boolean` | No | Возможность проставлять реакции на сообщения |
| `enable_logs` | `query` | `boolean` | No | Включить логирование. Запись когда читали сообщение. |
| `hidden_default` | `query` | `boolean` | No | Скрывать ли чат для новых участников. Только Арена. Только синхра чатов от ролей, если человек зашел сам или его пригласили, то параметр не отработает |
| `is_company` | `query` | `boolean` | No | Разрешить просматривать канал в СуперОрг |
| `create_link_additional` | `query` | `boolean` | No | Возможность создания дополнительных ссылок приглашения |
| `auto_create_thread` | `query` | `boolean` | No | Автоматическое создание треда при написании сообщения |
| `one_possible_pin` | `query` | `boolean` | No | Только одно сообщение в закрепе |
| `waiting_room_enabled` | `query` | `boolean` | No | Комната ожидания |
| `external_users_allowed` | `query` | `boolean` | No | Можно ли приглашать внешних юзеров (вне лензы) на звонок |
| `voice_user_limit` | `query` | `integer` | No | Лимит пользователей голосового канала: 0 — без ограничения, максимум 99. Только для голосовых каналов Арены |
| `always_write_notes` | `query` | `boolean` | No | Писать заметки: автостарт ИИ-заметок в каждом звонке, только при включённом enable_notes |
| `enable_notes` | `query` | `boolean` | No | Включать ИИ-заметки в звонках |
| `system_messages` | `query` | `boolean` | No | false — не создавать системные сообщения (добавление/удаление участников и т.п.) |
| `system_logs` | `query` | `boolean` | No | Системные логи: писать системные события в отдельный журнал канала (список доступен владельцу и админам). Независимо от system_messages |
| `change_sender` | `query` | `boolean` | No |  |
| `slow_mode` | `query` | `Ref: Types-Chat-Settings-SlowMode` | No | Медленный режим канала: участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено. Только групповые чаты |
| `auto_subscribe_topics` | `query` | `boolean` | No | Режим принудительного оповещения о топиках: при включении текущие участники подписываются на все топики канала, дальше подписка идёт по вступлениям в канал, привязкам команды и новым топикам. Выход из топика не возвращается. Только тематические каналы |

### `PUT` `/chat/{hash}/settings/change_sender` *(DEPRECATED)*
**Summary**: Установить настройку change_sender (настройка только для админа/овнера чата)  
**Operation ID**: `870dec623fb6af0a2d9f1a478142fb7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/chat/{hash}/settings/message_abuse_moderation`
**Summary**: Установить настройку message_abuse_moderation (модерация угроз в канале)  
**Operation ID**: `a663507076f45af05254a06e40ce520b`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация угроз в канале. INHERIT - наследовать настройку рабочей области, OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в канале)  
**Operation ID**: `9d0bcd772e2e084af3ef884c7439a95a`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация нежелательной лексики в канале. INHERIT - наследовать настройку рабочей области, OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_spam_moderation`
**Summary**: Установить настройку message_spam_moderation (модерация спама в канале)  
**Operation ID**: `21bfaf0c54dd8096129f84bff4b95579`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация спама в канале (реклама, контакты, ссылки). INHERIT - наследовать настройку рабочей области, OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в канале)  
**Operation ID**: `fa2bf1633b4cb5c28bd930037d055406`  

Переопределение настройки асинхронной ML-модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Асинхронная ML-модерация токсичности/оскорблений в канале (Stage 2). INHERIT - наследовать настройку рабочей области, OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании |

### `PUT` `/chat/{hash}/settings/slow_mode`
**Summary**: Медленный режим канала (настройка только для админа/овнера чата)  
**Operation ID**: `45585c47e3b19926ca426442e2ce14bf`  

Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено. Только групповые чаты: в личных чатах, заметках, беседах, тредах, звонках и чатах с ботами установка отклоняется (400). Смена доходит до участников событием subjectEdit.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Медленный режим канала. Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено |

### `PUT` `/chat/{hash}/settings/system_messages` *(DEPRECATED)*
**Summary**: Установить настройку system_messages (создавать системные сообщения, только для админа/овнера чата)  
**Operation ID**: `3de4b551af6fab901fda727216cf7a6d`  

false — не создавать системные сообщения (добавление/удаление участников и т.п.)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes | Создавать системные сообщения |

### `PUT` `/chat/{hash}/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `4d3b5cb41f13006fc53f91697e58139b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать канал |

### `PUT` `/chat/{hash}/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `eba6c0e06fdad82e361b631b0ebd2aea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать группу |

### `PUT` `/chat/{hash}/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `eca151302b60ce6d7f7e70a896282838`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может писать сообщения в канал |

### `POST` `/chat/{hash}/share`
**Summary**: Шаринг чата в другой чат  
**Operation ID**: `26fd9650d655fe3ba4607918e95c1228`  

#channel #chat #share

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата который шарить |
| `subject_hash` | `query` | Array of `string` | No | Идентификаторы чатов куда шарить |
| `content` | `query` | `string` | No | Сообщение |

### `GET` `/chat/{hash}/sound` *(DEPRECATED)*
**Summary**: Список звуков  
**Operation ID**: `c681a9f4c7be7f96e85121b197c467ce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/chat/{hash}/sound` *(DEPRECATED)*
**Operation ID**: `cf53c26f7345575b854c1b2b51581f56`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sound_id` | `query` | `string` | Yes |  |

### `PUT` `/chat/{hash}/sound` *(DEPRECATED)*
**Summary**: Sound On / Off  
**Operation ID**: `0058b76cd3a6b3cdf411b4c8ba5945ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `enabled` | `query` | `boolean` | Yes |  |

### `PUT` `/chat/{hash}/status`
**Summary**: Назначить статус чата  
**Operation ID**: `00b3cc2d713e9c294ef38d346c5e7428`  

Только голосовые

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `status` | `query` | `string` | Yes |  |

### `PUT` `/chat/{hash}/status/read`
**Summary**: Set subject status is_unread=false and read all message and all thread  
**Operation ID**: `15dd63f4f405b1a1acc4496c0a9bc576`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/status/unread`
**Summary**: Set subject status is_unread=true  
**Operation ID**: `c50c6fcac18a166fb29b5994ac7b3114`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/subscribe`
**Summary**: Подписка на тред  
**Operation ID**: `5e0974439837409a2c59419a30399ab9`  

Подписаться на тред. Публикует сокет-событие thread-subscribe (subscribe=true).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш треда |

### `GET` `/chat/{hash}/system_logs`
**Summary**: Журнал системных событий канала (только владелец и админы)  
**Operation ID**: `1ae872ef5c34c029e50545e94db711b3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/chat/{hash}/threads`
**Operation ID**: `a7cb19bf117705b7301d436c06af2f76`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `PUT` `/chat/{hash}/title` *(DEPRECATED)*
**Summary**: Сменить наименование  
**Operation ID**: `59a7369beddaeed5563f42a0e05d74de`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | Yes |  |

### `POST` `/chat/{hash}/unhidden`
**Summary**: Отобрзить чат  
**Operation ID**: `892cf26673c4563f5279b6d925083717`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/chat/{hash}/unsubscribe`
**Summary**: Отписка от треда  
**Operation ID**: `2a314d8991c4983461b4e4515d9077c8`  

Отписаться от треда. Публикует сокет-событие thread-subscribe (subscribe=false).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш треда |

### `DELETE` `/chat/{hash}/user`
**Summary**: Удалить пользователя из чата  
**Operation ID**: `475508a521e0f04fba542bddd03945b7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `POST` `/chat/{hash}/user`
**Summary**: Добавление участника(ов) в чат  
**Operation ID**: `747f083bc2011755c320b16f43c09ca4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `users` | `query` | Array of `string` | No | Список Хэшей пользователей |
| `all_users_company` | `query` | `boolean` | No | Добавить всех сотрудников компании (Будет проигнорирован параметр users) |

### `POST` `/chat/{hash}/user/{user_hash}/block`
**Summary**: Заблокировать пользователей  
**Operation ID**: `a45064a7541e2013e5edfdf033d4cac0`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `reason` | `query` | `string` | No |  |

### `DELETE` `/chat/{hash}/user/{user_hash}/unblock`
**Summary**: Разблокировать пользователей  
**Operation ID**: `5b0213b8a036d17052340bb281ce81b1`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `reason` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/users`
**Summary**: Список пользователей  
**Operation ID**: `3ff76ae54e9607485819851a3e43d00e`  

Сортировка по дате входа в чат

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `accept_roles` | `query` | `boolean` | No | Вернуть всех включая роли |
| `order` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/users/allow_invite`
**Summary**: Кого можно добавить в чат  
**Operation ID**: `96031a4fcdc66f4659397d93ebd3f5db`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `arena_id` | `query` | `string` | No |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 30 |

### `DELETE` `/chat/{hash}/watcher`
**Summary**: Удаление наблюдателя|ей  
**Operation ID**: `97cd5b25f7b311024f31c7fdfc5b9f7b`  

Удаляет пользователя или пользователей из списка наблюдателей если они там есть

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |

### `GET` `/chat/{hash}/watcher`
**Summary**: Список наблюдателей  
**Operation ID**: `d62415e6d1d55e1c60a09ac0ff62737d`  

Список наблюдателей тредса

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `POST` `/chat/{hash}/watcher`
**Summary**: Добавление наблюдателя|ей  
**Operation ID**: `d325abe77d7958e3808f7f1927a7827b`  

Добавляет пользователя или пользователей в список наблюдателей если их там нету

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |

### `PUT` `/chat/{hash}/write/end`
**Summary**: Finished typing/recording audio  
**Operation ID**: `a9256f6a5a3cd0056b8172be4175dad3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_audio` | `query` | `boolean` | No |  |

### `PUT` `/chat/{hash}/write/start`
**Summary**: Start typing/record audio  
**Operation ID**: `f230d12fa9e6fa57e0aacbe50a791321`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_audio` | `query` | `boolean` | No |  |

### `PUT` `/chat/{hash}/write_message/disable`
**Summary**: Возможность оставлять сообщения выключение  
**Operation ID**: `35d017970a4770ff9485ef95e888659e`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/write_message/enable`
**Summary**: Возможность оставлять сообщения включение  
**Operation ID**: `61f3d3a9176f532a599b67a87aa92b01`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/thread/{hash}`
**Summary**: Карточка треда (ThreadMetadata) — родитель, настройки, без сообщений  
**Operation ID**: `6867b12d6e1ba97db58f1c823c85a2c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/threads`
**Summary**: Список тредов пользователя (ThreadMetadata[]) — папка «Треды»  
**Operation ID**: `6a65d4e8f7ec0e9f7937bf368e569c5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No | Ограничить одним родительским чатом (необязательно). Единственный способ получить треды ИИ-агента: в общем списке (без этого параметра) они не отдаются. |
| `filter` | `query` | `string` | No | unread — только с непрочитанным, mentions — только с непрочитанными упоминаниями |
| `with_archived` | `query` | `boolean` | No | Вернуть также скрытые (hidden_at) и архивные (archived_at) треды. По умолчанию false — список «Треды» показывает только активные. true нужен там, где показывают историю целиком (agent-бот). |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/threads/unread`
**Summary**: Непрочитанные треды пользователя (для маппинга каунтеров на плашки) + агрегаты  
**Operation ID**: `56a214edc15f5c97ac51aebfac12caa8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No | Ограничить одним родительским чатом (необязательно) |
| `thread_hash` | `query` | `string` | No | Ограничить одним тредом (необязательно) |

---

<a id="tag-chat-draft"></a>
## Tag: Chat_Draft

### `GET` `/chat/draft`
**Summary**: Список всех черновиков по всем чатам где пользователь участник  
**Operation ID**: `2e71cd6ce30e9510ac15523967513f6f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды (вернет все записи которые обновились от данной метки) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `paginate` | `query` | `boolean` | No | При true возвращает объект с общим числом черновиков. По умолчанию возвращается массив черновиков. |

### `DELETE` `/chat/{hash}/draft`
**Operation ID**: `d659885e980a417453a97c045ce6f5d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/chat/{hash}/draft`
**Summary**: Get draft message in subject  
**Operation ID**: `0afdbc979e67c5e4c911a71e7fd8b9ff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/chat/{hash}/draft`
**Summary**: Set draft message and file in subject  
**Operation ID**: `b67764f033c489d1b1507c696dbc3c6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `query` | `string` | No |  |
| `links` | `query` | Array of `string` | No |  |
| `requestID` | `query` | `string` | No | Переменная просто для пробрасывания в сокет |
| `attachments` | `query` | Array of `string` | No |  |

---

<a id="tag-chat-get"></a>
## Tag: Chat_Get

### `GET` `/chat/activity` *(DEPRECATED)*
**Summary**: Панель активности  
**Operation ID**: `a3a2173fc9bbd6dd84f36c8773f8917b`  

#activity

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Chat-Activity-Type` | Yes | Тип выбираемых данных |
| `unread` | `query` | `boolean` | No | Только без прочитки (при false возвращает все) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/chat/allow_invite`
**Summary**: Список чатов куда можно пригласить(или нет)  
**Operation ID**: `3e94ecc7d96bf92a0bf935b9444778f7`  

В ответ придет hash чата и поле add. Поле add=true если пользователь админ/овнер чата или у чата стоит настройка user_add_user=true

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `s` | `query` | `string` | No | Поиск по названию канала (подстрока, регистронезависимо) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `GET` `/chat/channel/list`
**Summary**: Список каналов: открытые каналы воркспейса и закрытые каналы пользователя  
**Operation ID**: `31fe38a1b6f31e15ee0f5b798574f36a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 500 |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `company_id` | `query` | `integer` | No |  |
| `type` | `query` | `string` | No | По умолчанию ACTIVE; закрытые каналы пользователя возвращаются в обоих режимах |
| `only_my` | `query` | `boolean` | No | Участник чатов |

### `GET` `/chat/channel/list/count` *(DEPRECATED)*
**Summary**: Кол-во доступных каналов  
**Operation ID**: `c22b14dffa9dce81c0cbe643989d6c9c`  

#channel

### `GET` `/chat/get`
**Summary**: Список чатов / Синхронизация списка  
**Operation ID**: `a12f3c1bf15906da6ed475e620a64697`  

Если нет параметра date, то все данные будут приходить в created

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `only_thread` | `query` | `boolean` | No | Вернуть только треды |
| `date` | `query` | `integer` | No | Метка UTC секунды (от который выбрать чаты: создание/изменение/удаление) |
| `is_archive` | `query` | `boolean` | No | Вернуть только архивные |
| `is_private` | `query` | `boolean` | No | Вернуть только приватные |
| `arena_id` | `query` | `string` | No | Идентификатор сервера Arena |
| `is_hidden` | `query` | `boolean` | No | Вернуть скрытые (only thread) |
| `offset` | `query` | `integer` | No |  (only thread) |
| `limit` | `query` | `integer` | No | Max 100 (only thread) |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `light` | `query` | `boolean` | No | Лёгкий формат: для лички не отдаётся settings, а поле draft не считается (признак черновика — в is_draft, тело — из /drafts) |
| `no_counters` | `query` | `boolean` | No | Не считать count_unread/count_unread_alpha/reactions в списке (вернутся 0/null). Бейджи брать из /chat/counters. Резко ускоряет первичную загрузку. |
| `paginate` | `query` | `boolean` | No | Пагинация основного списка (только первичная загрузка без date). Использует limit/offset, сортировка по last_message_at DESC. В ответе response.more=true, если есть ещё страницы — грузить фоном, увеличивая offset. Если параметр не передан — поведение задаётся env CHAT_GET_DEFAULT_PAGINATE (по умолчанию выкл = весь список, совместимость). paginate=0 принудительно отключает. |
| `message_direct_only` | `query` | `boolean` | No | Превью последнего сообщения (message) считать только для личных чатов (личка/беседа/локальный); каналам придёт null. Режим "Секции", где превью каналов не нужно: ответ отдаётся быстрее, лички при этом приходят с превью (без дедупа с /chat/get/direct). |
| `no_draft` | `query` | `boolean` | No | Не считать поле draft (вернётся null). На `is_draft` не влияет: оно отдаётся всегда. Тело черновика брать из `/drafts`. |

### `GET` `/chat/get/direct`
**Summary**: Список чатов Директ (Приватные чаты/Локальный чат/Беседы) / Синхронизация списка  
**Operation ID**: `599a6e01e6e909e174fb863395531560`  

#get #direct Если нет параметра date, то все данные будут приходить в объект created

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды (от который выбрать чаты: создание/изменение/удаление) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `no_message` | `query` | `boolean` | No | Не отдавать превью последнего сообщения (message). По умолчанию отдаётся. |

### `GET` `/chat/get/topic` *(DEPRECATED)*
**Summary**: Список топиков / Синхронизация списка топиков  
**Operation ID**: `49af8b80e8451802b3613c74c613b6ba`  

#get #thread #topic  Только треды по сообщениям где пользователь участник(вотчер). Заменён на /threads

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/chat/info`
**Summary**: Статичная инфа о чате (CHAT_INFO)  
**Operation ID**: `811295365f2de503faec2558ba8f8bb6`  

Статичная информация о чате + settings (кэшируемая). Не содержит счётчиков непрочитанного/реакций/меток — их брать из /chat/counters и списка. Поле counters — сколько в чате сообщений, фото, видео, голосовых, документов, аудио и ссылок (messages, photo, video, voice, documents, audio, links) в окне видимости участника, без удалённых; видеосообщения-кружки (CLIP) в video не учитываются; у не-участника поля нет. Кэшируется отдельно от остального ответа (CHAT_INFO_COUNTERS_TTL_SECONDS, по умолчанию 300) и сбрасывается при отправке, правке и удалении сообщения. Для КАНАЛОВ (channel/channel_public) ответ обезличен и общий на всех: без role/notification (они в списке чатов и в chat-* событиях) и без channel_type (тип канала определяется по type), а settings.write_message — настройка чата, а не персональное право (клиент считает своё право сам из write_message_who + who_write_message_in_channel + своей роли). Такой ответ отдаётся с ETag и Cache-Control: private, no-cache — повторный запрос с If-None-Match получает 304 без тела, права при этом проверяются каждый раз. Диалоги/группы/треды идут персональным путём с Cache-Control: no-store, их контракт прежний. Отключается CHAT_INFO_SHARED=0 / CHAT_INFO_HTTP_REVALIDATE=0.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes | Идентификатор чата |

### `GET` `/chat/last_messages`
**Summary**: Последние сообщения по чатам (батч)  
**Operation ID**: `82cbcd1e512ca5eba8d21b8a59f98d40`  

Последнее сообщение каждого чата пользователя одним батчем. Позволяет держать список чатов в кэше без превью, а превью догружать отдельно (как счётчики). Ответ — объект { "<hash>": Message|null }, время последнего сообщения — created_at_ms блока message. С date=<метка> вернёт только чаты, где последнее сообщение изменилось (дельта), включая удаления.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Ограничить конкретными чатами (иначе — по всем видимым) |
| `date` | `query` | `integer` | No | Дельта: last_message_at >= метки (UTC, сек) либо удаление сообщения после метки |

### `GET` `/chat/list/static`
**Summary**: Список чатов (статика)  
**Operation ID**: `3cecfa24344bc28af980199fb7b04d22`  

Список чатов, только СТАТИКА: без счётчиков/реакций/меток и без последнего сообщения — они не считаются, ответ легче. Признак черновика (is_draft) отдаётся, тело черновика — из /chat/{hash}/draft. Счётчики+метки брать из /chat/counters?full=1, последнее сообщение — из /chat/last_messages. ВСЕГДА возвращает полный список (без пагинации) — для корректной раскладки по папкам/секциям/сортировке. Поддерживает фильтры (arena_id/is_private/is_archive) и дельту (date). Эквивалент /chat/get?light=1&no_counters=1&no_message=1.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Идентификатор арены |
| `is_private` | `query` | `boolean` | No | Только личка/беседы |
| `is_archive` | `query` | `boolean` | No | Только архивные |
| `date` | `query` | `integer` | No | Дельта: вернуть только изменившиеся с указанной метки |

### `GET` `/chat/popular`
**Summary**: Популярные чаты  
**Operation ID**: `7516c705d515802740f8d8f534268fb5`  

#popular

### `GET` `/chat/read_states`
**Summary**: Состояние прочтения каналов серверов: метка, упоминания, число в режиме «все сообщения»  
**Operation ID**: `7d28299b1a6edabf7ea392fa383fdc13`  

Полный ответ без date, дельта с date (метка из прошлого ответа, мс). count_unread приходит только у каналов сервера в режиме ALL, 100 = «99+». last_read_num — номер сообщения ленты (num), по который прочитано, не убывает; непрочитанные = last_message_num − last_read_num. servers — режим счётчика по серверам (без hash). За флагом CHAT_READ_STATES.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Дельта: метка date из прошлого ответа (мс) |
| `hash` | `query` | Array of `string` | No | Ограничить каналами (через запятую, до 100) |

### `GET` `/chat/{hash}`
**Summary**: Subject information  
**Operation ID**: `8d0be51f3ac4829cd80199dc79ac616a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |

### `GET` `/chat/{hash}/attachments`
**Summary**: Список файлов  
**Operation ID**: `4b4fe77e0b843e1d7578b819de651fd7`  

Два режима. Лента (без offset и sort): порции от новых к старым, якорь — before/after (id сообщения, само не включается); без якоря — самые новые. Файлы одного сообщения на порции не рвутся, поэтому порция может быть чуть меньше limit. Старый режим (offset и/или sort) — постранично, как раньше. Вложения видеосообщений-кружков (тип сообщения CLIP) не возвращаются ни в одном режиме и не учитываются в count: кружок — сообщение, а не файл чата.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |
| `before` | `query` | `integer` | No | Файлы из сообщений старше этого (id сообщения, само не включается). Не сочетается с after, offset, sort |
| `after` | `query` | `integer` | No | Файлы из сообщений новее этого (id сообщения, само не включается). Не сочетается с before, offset, sort |
| `sort` | `query` | `Ref: Types-File-Sort` | No |  |
| `type` | `query` | Array of `Ref: Types-File-Type` | No |  |
| `order` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/export`
**Summary**: Выгрузить чат в файл  
**Operation ID**: `4429f28cd6da7168d37d697479f79d40`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `from_date` | `query` | `integer` | No |  |
| `to_date` | `query` | `integer` | No |  |

### `GET` `/chat/{hash}/links`
**Summary**: Список ссылок  
**Operation ID**: `f19352c2bc05bae695c660ae98fff415`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |
| `sort` | `query` | `Ref: Types-Link-Sort` | No |  |
| `order` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/system_logs`
**Summary**: Журнал системных событий канала (только владелец и админы)  
**Operation ID**: `1ae872ef5c34c029e50545e94db711b3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/chat/{hash}/threads`
**Operation ID**: `a7cb19bf117705b7301d436c06af2f76`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/thread/{hash}`
**Summary**: Карточка треда (ThreadMetadata) — родитель, настройки, без сообщений  
**Operation ID**: `6867b12d6e1ba97db58f1c823c85a2c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/threads`
**Summary**: Список тредов пользователя (ThreadMetadata[]) — папка «Треды»  
**Operation ID**: `6a65d4e8f7ec0e9f7937bf368e569c5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No | Ограничить одним родительским чатом (необязательно). Единственный способ получить треды ИИ-агента: в общем списке (без этого параметра) они не отдаются. |
| `filter` | `query` | `string` | No | unread — только с непрочитанным, mentions — только с непрочитанными упоминаниями |
| `with_archived` | `query` | `boolean` | No | Вернуть также скрытые (hidden_at) и архивные (archived_at) треды. По умолчанию false — список «Треды» показывает только активные. true нужен там, где показывают историю целиком (agent-бот). |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/threads/unread`
**Summary**: Непрочитанные треды пользователя (для маппинга каунтеров на плашки) + агрегаты  
**Operation ID**: `56a214edc15f5c97ac51aebfac12caa8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No | Ограничить одним родительским чатом (необязательно) |
| `thread_hash` | `query` | `string` | No | Ограничить одним тредом (необязательно) |

---

<a id="tag-chat-settings"></a>
## Tag: Chat_Settings

### `PUT` `/chat/{hash}/settings`
**Summary**: Установить настройки  
**Operation ID**: `f6ca38e06d21b139b39c679305d53492`  

Если параметр не передавать он будет проигнорирован

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `view_history` | `query` | `boolean` | No | Видеть полную историю чата |
| `user_add_user` | `query` | `boolean` | No | Возможность добавлять участников из своей рабочей области |
| `user_add_other_user` | `query` | `boolean` | No | Возможность добавлять участников из чужой рабочей области |
| `message_copy_forward_download` | `query` | `boolean` | No | Копировать, сохранять и пересылать данные |
| `create_call` | `query` | `boolean` | No | Возможность совершить звонок |
| `edit_message` | `query` | `boolean` | No | Редактировать отправленные сообщения |
| `write_message` | `query` | `boolean` | No | Могут писать в этом чате (ВСЕ участники включая админов) |
| `write_message_who` | `query` | `Ref: Types-Chat-Settings-WriteMessageWho` | No | Кто может писать сообщения |
| `write_message_thread` | `query` | `boolean` | No | Могут писать комментарии в этом чате (ВСЕ участники включая админов) |
| `write_message_thread_who` | `query` | `Ref: Types-Chat-Settings-WriteMessageThreadWho` | No | Кто может писать комментарии |
| `alpha_message` | `query` | `boolean` | No | Возможность использовать альфу в сообщениях |
| `add_reaction` | `query` | `boolean` | No | Возможность проставлять реакции на сообщения |
| `enable_logs` | `query` | `boolean` | No | Включить логирование. Запись когда читали сообщение. |
| `hidden_default` | `query` | `boolean` | No | Скрывать ли чат для новых участников. Только Арена. Только синхра чатов от ролей, если человек зашел сам или его пригласили, то параметр не отработает |
| `is_company` | `query` | `boolean` | No | Разрешить просматривать канал в СуперОрг |
| `create_link_additional` | `query` | `boolean` | No | Возможность создания дополнительных ссылок приглашения |
| `auto_create_thread` | `query` | `boolean` | No | Автоматическое создание треда при написании сообщения |
| `one_possible_pin` | `query` | `boolean` | No | Только одно сообщение в закрепе |
| `waiting_room_enabled` | `query` | `boolean` | No | Комната ожидания |
| `external_users_allowed` | `query` | `boolean` | No | Можно ли приглашать внешних юзеров (вне лензы) на звонок |
| `voice_user_limit` | `query` | `integer` | No | Лимит пользователей голосового канала: 0 — без ограничения, максимум 99. Только для голосовых каналов Арены |
| `always_write_notes` | `query` | `boolean` | No | Писать заметки: автостарт ИИ-заметок в каждом звонке, только при включённом enable_notes |
| `enable_notes` | `query` | `boolean` | No | Включать ИИ-заметки в звонках |
| `system_messages` | `query` | `boolean` | No | false — не создавать системные сообщения (добавление/удаление участников и т.п.) |
| `system_logs` | `query` | `boolean` | No | Системные логи: писать системные события в отдельный журнал канала (список доступен владельцу и админам). Независимо от system_messages |
| `change_sender` | `query` | `boolean` | No |  |
| `slow_mode` | `query` | `Ref: Types-Chat-Settings-SlowMode` | No | Медленный режим канала: участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено. Только групповые чаты |
| `auto_subscribe_topics` | `query` | `boolean` | No | Режим принудительного оповещения о топиках: при включении текущие участники подписываются на все топики канала, дальше подписка идёт по вступлениям в канал, привязкам команды и новым топикам. Выход из топика не возвращается. Только тематические каналы |

### `PUT` `/chat/{hash}/settings/change_sender` *(DEPRECATED)*
**Summary**: Установить настройку change_sender (настройка только для админа/овнера чата)  
**Operation ID**: `870dec623fb6af0a2d9f1a478142fb7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/chat/{hash}/settings/message_abuse_moderation`
**Summary**: Установить настройку message_abuse_moderation (модерация угроз в канале)  
**Operation ID**: `a663507076f45af05254a06e40ce520b`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация угроз в канале. INHERIT - наследовать настройку рабочей области, OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в канале)  
**Operation ID**: `9d0bcd772e2e084af3ef884c7439a95a`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация нежелательной лексики в канале. INHERIT - наследовать настройку рабочей области, OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_spam_moderation`
**Summary**: Установить настройку message_spam_moderation (модерация спама в канале)  
**Operation ID**: `21bfaf0c54dd8096129f84bff4b95579`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация спама в канале (реклама, контакты, ссылки). INHERIT - наследовать настройку рабочей области, OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/chat/{hash}/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в канале)  
**Operation ID**: `fa2bf1633b4cb5c28bd930037d055406`  

Переопределение настройки асинхронной ML-модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Асинхронная ML-модерация токсичности/оскорблений в канале (Stage 2). INHERIT - наследовать настройку рабочей области, OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании |

### `PUT` `/chat/{hash}/settings/require_tag`
**Summary**: Требовать тег при создании сообщения(публикации)  
**Operation ID**: `73e31612dda3ce31c18d441e9b753dd7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/chat/{hash}/settings/slow_mode`
**Summary**: Медленный режим канала (настройка только для админа/овнера чата)  
**Operation ID**: `45585c47e3b19926ca426442e2ce14bf`  

Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено. Только групповые чаты: в личных чатах, заметках, беседах, тредах, звонках и чатах с ботами установка отклоняется (400). Смена доходит до участников событием subjectEdit.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Медленный режим канала. Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено |

### `PUT` `/chat/{hash}/settings/system_messages` *(DEPRECATED)*
**Summary**: Установить настройку system_messages (создавать системные сообщения, только для админа/овнера чата)  
**Operation ID**: `3de4b551af6fab901fda727216cf7a6d`  

false — не создавать системные сообщения (добавление/удаление участников и т.п.)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes | Создавать системные сообщения |

### `PUT` `/chat/{hash}/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `4d3b5cb41f13006fc53f91697e58139b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать канал |

### `PUT` `/chat/{hash}/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `eba6c0e06fdad82e361b631b0ebd2aea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать группу |

### `PUT` `/chat/{hash}/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `eca151302b60ce6d7f7e70a896282838`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может писать сообщения в канал |

---

<a id="tag-chat-tag"></a>
## Tag: Chat_Tag

### `PUT` `/chat/{hash}/settings/require_tag`
**Summary**: Требовать тег при создании сообщения(публикации)  
**Operation ID**: `73e31612dda3ce31c18d441e9b753dd7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `GET` `/chat/{hash}/tag`
**Summary**: Список тегов канала  
**Operation ID**: `eb79cdf570425ddf4e74f4e3dd0fc66d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `POST` `/chat/{hash}/tag`
**Summary**: Создать тег  
**Operation ID**: `7b32f1bc86cfd8ce2ea690040ad73d36`  

Имя тега уникально в пределах чата (сравнение регистронезависимое, с нормализацией пробелов). Повтор — 400 «tag name already exists» (CHAT_0238). icon — код эмодзи (hex code points через дефис, например 1f600), некорректный — 400 «incorrect icon» (CHAT_0237).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `name` | `body (multipart/form-data)` | `string` | Yes | Название (макс 20 символов) |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет (например HEX) |
| `icon` | `body (multipart/form-data)` | `string` | No | Код эмодзи — unicode code points в hex через дефис (например 1f600, 1f468-200d-1f4bb); пусто — без иконки |
| `admin_only` | `body (multipart/form-data)` | `boolean` | No | Только админ может ставить тег |
| `position` | `body (multipart/form-data)` | `number` | No | Сортировка |

### `GET` `/chat/{hash}/tag/message`
**Summary**: Список сообщений по нескольким тегам (сортировка по дате)  
**Operation ID**: `f773536eca28b02beb6cf0aca8bc4135`  

Лента сообщений канала, помеченных любым (mode=any) или всеми (mode=all) выбранными тегами; публикация с несколькими выбранными тегами возвращается один раз. tags[] — теги этого канала: чужой или удалённый тег — 400 «tag not found» (CHAT_0254), пустой список — 400 (CHAT_0255), больше 20 — 400 (CHAT_0256). Курсор общий для всей выборки: date (UTC секунды) последней полученной публикации и hash_message — её hash; без hash_message курсор только по date, и публикации с одинаковым create_date могут теряться или повторяться на границе страниц. hash_message без date игнорируется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `tags[]` | `query` | Array of `string` | Yes | Идентификаторы тегов канала (1..20) |
| `mode` | `query` | `string` | No | any — с любым из тегов, all — со всеми тегами |
| `limit` | `query` | `integer` | No | Кол-во сообщений (макс 30) |
| `sort` | `query` | `string` | No | Сортировка по дате |
| `date` | `query` | `integer` | No | Метка UTC секунды (курсор). Опционально |
| `hash_message` | `query` | `string` | No | Hash последней полученной публикации (tie-breaker курсора, используется вместе с date). Опционально |

### `DELETE` `/chat/{hash}/tag/{hash_tag}`
**Summary**: Удалить тег  
**Operation ID**: `302121e44dfc19154a220846a4361ef0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |

### `PATCH` `/chat/{hash}/tag/{hash_tag}`
**Summary**: Редактировать тег  
**Operation ID**: `7ee09fb805d903a90c08292f219e9494`  

Если параметр не передавать он будет проигнорирован. Переименование в имя уже существующего в этом чате тега — 400 «tag name already exists» (CHAT_0243, сам тег дублем себе не считается). icon: не передан — не меняется, пустая строка — снимает иконку, некорректный код — 400 «incorrect icon» (CHAT_0244).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |
| `name` | `body (multipart/form-data)` | `string` | No | Название (макс 20 символов) |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет (например HEX) |
| `icon` | `body (multipart/form-data)` | `string` | No | Код эмодзи — unicode code points в hex через дефис (например 1f600, 1f468-200d-1f4bb); пустая строка — снять иконку |
| `admin_only` | `body (multipart/form-data)` | `boolean` | No | Только админ может ставить тег |
| `position` | `body (multipart/form-data)` | `number` | No | Сортировка |

### `GET` `/chat/{hash}/tag/{hash_tag}/message`
**Summary**: Список сообщений по тегу (сортировка по дате)  
**Operation ID**: `cd8b6a35a9333ef04646929598e043a2`  

Возвращает сообщения канала, помеченные данным тегом, отсортированные по дате создания.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |
| `limit` | `query` | `integer` | No | Кол-во сообщений (макс 30) |
| `sort` | `query` | `string` | No | Сортировка по дате |
| `date` | `query` | `integer` | No | Метка UTC секунды (курсор). Опционально |

---

<a id="tag-chat-user"></a>
## Tag: Chat_User

### `DELETE` `/chat/{hash}/user`
**Summary**: Удалить пользователя из чата  
**Operation ID**: `475508a521e0f04fba542bddd03945b7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `POST` `/chat/{hash}/user`
**Summary**: Добавление участника(ов) в чат  
**Operation ID**: `747f083bc2011755c320b16f43c09ca4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `users` | `query` | Array of `string` | No | Список Хэшей пользователей |
| `all_users_company` | `query` | `boolean` | No | Добавить всех сотрудников компании (Будет проигнорирован параметр users) |

### `POST` `/chat/{hash}/user/{user_hash}/block`
**Summary**: Заблокировать пользователей  
**Operation ID**: `a45064a7541e2013e5edfdf033d4cac0`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `reason` | `query` | `string` | No |  |

### `DELETE` `/chat/{hash}/user/{user_hash}/unblock`
**Summary**: Разблокировать пользователей  
**Operation ID**: `5b0213b8a036d17052340bb281ce81b1`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `reason` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/users`
**Summary**: Список пользователей  
**Operation ID**: `3ff76ae54e9607485819851a3e43d00e`  

Сортировка по дате входа в чат

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `accept_roles` | `query` | `boolean` | No | Вернуть всех включая роли |
| `order` | `query` | `string` | No |  |

### `GET` `/chat/{hash}/users/allow_invite`
**Summary**: Кого можно добавить в чат  
**Operation ID**: `96031a4fcdc66f4659397d93ebd3f5db`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `arena_id` | `query` | `string` | No |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 30 |

---

<a id="tag-company"></a>
## Tag: Company

### `DELETE` `/company`
**Summary**: Удалить компанию  
**Operation ID**: `fc55f4ae14e370c3ddef61b449c8544b`  

Сначала вызовите метод без передачи параметра code

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании |
| `code` | `query` | `string` | No | Код подтверждения |

### `GET` `/company`
**Summary**: Информация о компании  
**Operation ID**: `a46b7ff16083d960a0643cfa0b2cbd3a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании |
| `date` | `query` | `integer` | No | Дата обновления. Вернет полный профиль если дата меньше дате по базе |

### `PATCH` `/company`
**Summary**: Изменить данные по компании  
**Operation ID**: `9cf577fbcc5434bf3e2d038d1e911c76`  

Частичное обновление компании: изменяются только переданные поля, возвращает объект компании. Не передано ни `title`, ни `description` — `COMPANY_0068`. Право — только у владельца и администратора компании, иначе `COMPANY_0069`. Переданное пустой строкой (или строкой `null`) поле очищается; отсутствующий ключ означает «не менять».

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор компании (для Organization/SuperOrg); по умолчанию — компания текущего пользователя. |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование компании: не более 255 символов. Значение длиннее не отклоняется на уровне API: оно молча урезается до 1024 символов, поэтому строка длиной 256…1024 символов завершается ошибкой сервера (HTTP 500) вместо 4xx. Последовательности пробелов схлопываются в один, края обрезаются. Пустая строка очищает поле. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание компании: не более 1024 символов; значение длиннее не отклоняется, но сохраняется усечённым до 1024. Последовательности пробелов схлопываются в один, края обрезаются. Пустая строка очищает поле. |

### `POST` `/company`
**Summary**: Создание компании  
**Operation ID**: `2984122ba195914652fcdc058b3a88e8`  

Создаёт дочернюю компанию (родителем становится текущая) и возвращает её объект. Доступно, только если текущая компания — головная (SuperOrg) либо на тарифе организации, иначе `COMPANY_0094`. Из полей проверяется только `domain`: все его проблемы (пусто, недопустимые символы, занят, зарезервирован) схлопнуты в один код `COMPANY_0076`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `domain` | `body (multipart/form-data)` | `string` | No | Индивидуальный домен компании: 1–50 символов, латиница, цифры, `_` и `-`. Приводится к нижнему регистру, пробелы удаляются по всей строке; строка длиннее 50 символов молча урезается до 50 (ошибки не будет). Домен должен быть свободен и отсутствовать в чёрном списке — любая из этих причин даёт `COMPANY_0076`. |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование компании: не более 255 символов. Значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Пустое значение — наименование возьмётся из домена. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание компании: не более 2000 символов. ВНИМАНИЕ: при создании компании поле принимается, но не сохраняется — описание можно задать только через `PATCH /company`. |

### `POST` `/company/avatar/{hash}`
**Summary**: Добавить аватарку  
**Operation ID**: `ef9a8cc2ccb8df3f610a7f2f6bad8496`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |

### `DELETE` `/company/background`
**Summary**: Удалить фон  
**Operation ID**: `396df91dec9c3cca67bb6e4f1b95f644`  

### `POST` `/company/background/{hash_background}`
**Summary**: Установить фон  
**Operation ID**: `ad71b9ef036a0159e76e5d051ac42766`  

Перед загрузкой фона получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_background` | `path` | `string` | Yes |  |

### `DELETE` `/company/banner`
**Summary**: Снять баннер компании  
**Operation ID**: `80c677f34284788febeb3b25dffe27b9`  

Снимает активный файл баннера компании. Снятие доступно всегда, в том числе на FREE: баннер «доживает» до возврата тарифа. Файл остаётся в таблице до сбора мусора

### `POST` `/company/banner/apply`
**Summary**: Применить файл баннера компании  
**Operation ID**: `3ae522ad467f7b0a1d06e9fdc8f96591`  

Применяет загруженный файл баннера ко всей компании. Файл должен быть загружен текущим пользователем и не быть применённым; применение файла доступно только платному тарифу компании, на FREE доступен только HEX-цвет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `banner_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PUT` `/company/banner/color`
**Summary**: Задать HEX-цвет баннера компании  
**Operation ID**: `4728f69c1c37ef1e00748103b42129d9`  

Задаёт HEX-цвет баннера компании — свободный тариф, доступно всегда: цвет это бесплатный fallback, платный тариф компании нужен только на файл баннера. Формат строго #RRGGBB, сокращение #RGB не принимается. Пустое или отсутствующее значение снимает цвет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `color` | `body (multipart/form-data)` | `string` | No | HEX-цвет вида #RRGGBB; пусто — снять цвет |

### `GET` `/company/banner/invite`
**Summary**: Был ли показан баннер приглашения пользователей  
**Operation ID**: `5d8c722bae25c72d9aaafc86d2dd4ea5`  

### `PUT` `/company/banner/invite`
**Summary**: Поставить отметку был показан баннер приглашения  
**Operation ID**: `d07ecdcc06c70be180fbdc518481e6ac`  

### `GET` `/company/children`
**Summary**: Список нижестоящих компаний + моя компания  
**Operation ID**: `ec895e6ecdee36194746344efe2eec49`  

### `GET` `/company/count/user`
**Summary**: Кол-во участников компании  
**Operation ID**: `03e6bb0448d2dc35bf8ba00038d10c9e`  

Список участников компании исключая удаленных

### `GET` `/company/domain`
**Summary**: Проверка свободности домена (@domain)  
**Operation ID**: `2c8c65f65c48c693d58ab42960ab014b`  

Проверяет, можно ли занять домен: возвращает `true`, если домен валиден и свободен, и `false` в противном случае. Отдельной ошибки для занятого или невалидного домена нет — это успешный ответ 200 со значением `false`. Единственная ошибка — `COMPANY_0003` для пользователя без прав владельца или администратора.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. Нужен только для проверки прав. |
| `value` | `query` | `string` | Yes | Домен для проверки: 1–50 символов, латиница, цифры, `_` и `-`. Приводится к нижнему регистру, пробелы удаляются по всей строке; строка длиннее 50 символов молча урезается до 50. Невалидный или занятый домен возвращает `false`, а не ошибку. |

### `PUT` `/company/domain`
**Summary**: Изменить домен компании  
**Operation ID**: `af7805db9dc6cd99c447fcade9f0c102`  

Заменяет домен компании и уведомляет её пользователей. Право — только у владельца и администратора компании, иначе `COMPANY_0003`. Возвращает `true`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. |
| `value` | `body (multipart/form-data)` | `string` | Yes | Новый домен: 1–50 символов, латиница, цифры, `_` и `-`. Приводится к нижнему регистру, пробелы удаляются по всей строке; строка длиннее 50 символов молча урезается до 50 (ошибки не будет). Пустое значение — `COMPANY_0004`. Недопустимые символы, занятый домен или имя из чёрного списка схлопнуты в один код `COMPANY_0005`. |

### `GET` `/company/emoji_status`
**Summary**: Список базовых статусов пользователей  
**Operation ID**: `5289de9844db8a09a115764c53d6b446`  

### `PUT` `/company/emoji_status`
**Summary**: Сохранение базовых статусов пользователя  
**Operation ID**: `36c0085a67d70aed191ca485ea44acde`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `object` | Yes | time может быть или null или секунды(сколько активен статус)   статусов должно быть 5  Доступные type_type в Types-Profile-EmojiStatusTime                                   При time_type:'CUSTOM' доступно поле time |

### `GET` `/company/info/{name}`
**Summary**: Публичная информация о компании  
**Operation ID**: `e01dc97218e3545c7aa16099800dfa6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `path` | `string` | Yes |  |

### `GET` `/company/invite`
**Summary**: Список приглашений пользователей в компанию  
**Operation ID**: `1df9768ff2540f87ee3d22b672a8ff08`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `POST` `/company/invite/link`
**Summary**: Создать пригласительную ссылку в компанию (на n+ человек)  
**Operation ID**: `9514572161741f3129c32d0055cf0533`  

Создает публичную ссылку с ограничением на кол-во регистраций<br> В ответ придет ссылка при переходе на неё будет редирект на сайт с параметрами `?code=_hash_&domain=_company_name_`

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `count` | `body (multipart/form-data)` | `integer` | No | Кол-во возможных регистраций по ссылке |
| `expired_at` | `body (multipart/form-data)` | `integer` | No | Срок жизни ссылки(дата вида timestamp) |

### `DELETE` `/company/invite/user/{hash}`
**Summary**: Удалить/Отменить приглашение на конкретного пользователя  
**Operation ID**: `a623536a7842e3e2194d5f704103a5c0`  

Выставляет expired_at=now(), открепляет профиль от учетки и помечает профиль DELETE

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |

### `POST` `/company/invite/user/{hash}/resend`
**Summary**: Отправить повторно приглашение на email  
**Operation ID**: `b15af7d6bb010269aad904fd595c6c8f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |

### `DELETE` `/company/invite/{hash}`
**Summary**: Удалить приглашение  
**Operation ID**: `4c88590377af9e64866ce61b43f81226`  

Для ссылки выставляет expired_at=now()

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор приглашения |

### `GET` `/company/organization`
**Summary**: Список всех компаний объединенных одним родителем  
**Operation ID**: `1b33267d96ccfd87b16e000c0f4f1966`  

### `PUT` `/company/position`
**Summary**: Изменить позицию компании  
**Operation ID**: `b662da55065086bc58dcc28ea610460e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `number` | Yes |  |

### `GET` `/company/section`
**Summary**: Список секций компании  
**Operation ID**: `34124d3c38d68fe536c84dbb36abf93b`  

Возвращает секции компании в порядке `position`. Если у компании отключена настройка `company_section`, возвращается пустой список.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. |

### `POST` `/company/section`
**Summary**: Создать секцию компании  
**Operation ID**: `d0d3709b6706b7998c7182c2fcefb84b`  

Создаёт служебную секцию компании (type=CUSTOM) и возвращает её объект. Доступно владельцу и администраторам компании, на тарифе FREE недоступно. Все значения передаются в query (тело запроса не читается).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. |
| `title` | `query` | `string` | No | Название секции компании: не более 255 символов. Значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Последовательности пробелов схлопываются в один, края обрезаются; пустое значение допустимо. |
| `position` | `query` | `number` | No | Позиция сортировки: `0` — самая верхняя; не передано ⇒ 500, то есть секция ставится в конец списка; при 500 позиция автоматически берётся после последней существующей. |
| `chat_type` | `query` | Array of `string` | No | Типы чатов, попадающих в секцию. Список передаётся через запятую одним параметром; количество элементов не ограничено. |
| `icon` | `query` | `string` | No | Имя/идентификатор иконки секции: не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Пустое значение допустимо. |
| `chat_hash` | `query` | Array of `string` | No | UUID чатов, закреплённых за секцией. Список передаётся через запятую одним параметром. Некорректные UUID отбрасываются без ошибки. |

### `DELETE` `/company/section/{hash}`
**Summary**: Удалить секцию компании  
**Operation ID**: `4006e7a118033ebf0c37ff23d79ac5eb`  

Удаляет секцию компании. Доступно владельцу и администраторам компании, на тарифе FREE недоступно (COMPANY_0015). Возвращает `true`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании. |
| `hash` | `path` | `string` | Yes | UUID секции компании. |

### `PUT` `/company/section/{hash}`
**Summary**: Редактировать секцию компании  
**Operation ID**: `228a2195efb61e51bb1e8d53db8f5dc8`  

Полностью перезаписывает поля секции компании и возвращает её объект: переданные значения замещают прежние, поэтому непропущенные поля сбрасываются в пустые. Доступно владельцу и администраторам компании, на тарифе FREE недоступно.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании. |
| `hash` | `path` | `string` | Yes | UUID секции компании. Пустой UUID ⇒ COMPANY_0007, секция не найдена или правка не выполнена ⇒ COMPANY_0008. |
| `title` | `query` | `string` | No | Новое название секции, не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. В отличие от создания, нормализация пробелов НЕ выполняется. Пустое значение очищает название. |
| `position` | `query` | `number` | No | Позиция: `0` — самая верхняя; не передано ⇒ 500, то есть позиция сбрасывается; при 500 позиция автоматически берётся после последней существующей. |
| `chat_type` | `query` | Array of `string` | No | Типы чатов, попадающих в секцию. Список передаётся через запятую одним параметром; не передан ⇒ список очищается. |
| `icon` | `query` | `string` | No | Иконка секции, не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Пустое значение очищает иконку. |
| `chat_hash` | `query` | Array of `string` | No | UUID чатов, закреплённых за секцией. Список передаётся через запятую одним параметром. Некорректные UUID отбрасываются без ошибки; не передан ⇒ список очищается. |

### `PUT` `/company/settings`
**Summary**: Настрокий компании  
**Operation ID**: `09d89b91ce6421b87d78bcaf878056c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `who_can_create_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_voice_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_voice_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_invite_user` | `body (multipart/form-data)` |  | No |  |
| `available_users_in_global_search` | `body (multipart/form-data)` |  | No |  |
| `notification_new_user_in_company` | `body (multipart/form-data)` |  | No |  |
| `view_contact_book_company` | `body (multipart/form-data)` |  | No |  |
| `view_contact_book_organization` | `body (multipart/form-data)` |  | No |  |
| `enable_integration` | `body (multipart/form-data)` |  | No |  |
| `who_write_message_in_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_archive_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_add_users_in_group_or_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_call_in_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_call_in_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_team` | `body (multipart/form-data)` |  | No |  |
| `message_content_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_toxicity_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_spam_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_abuse_moderation` | `body (multipart/form-data)` |  | No |  |
| `office_online_allowed` | `body (multipart/form-data)` | `boolean` | No |  |
| `disable_profile_decorations` | `body (multipart/form-data)` | `boolean` | No |  |
| `shared_cross_visibility` | `body (multipart/form-data)` | `boolean` | No |  |

### `GET` `/company/settings/automod`
**Summary**: Получить правила Автомода компании  
**Operation ID**: `b0c70fa329c125b16afd55c0f58dc412`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |

### `POST` `/company/settings/automod`
**Summary**: Создать правило Автомода компании  
**Operation ID**: `75da851462cc82c065dcb96e51711b2f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `DELETE` `/company/settings/automod/{rule_id}`
**Summary**: Удалить правило Автомода компании  
**Operation ID**: `29c8e314de34f095ebf96fea149850f7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `GET` `/company/settings/automod/{rule_id}`
**Summary**: Получить правило Автомода компании  
**Operation ID**: `2a71811bc5c5ecff745c1d7d4b16fd7f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `PATCH` `/company/settings/automod/{rule_id}`
**Summary**: Изменить правило Автомода компании  
**Operation ID**: `4530915f92f27abcd3e5cb3116b74b21`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `PUT` `/company/settings/available_users_in_global_search` *(DEPRECATED)*
**Summary**: Установить настройку available_users_in_global_search  
**Operation ID**: `eb1e600e23fb8ffef72b25c8890192d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/company_section` *(DEPRECATED)*
**Summary**: Установить настройку company_section  
**Operation ID**: `5dd413da14c48dee65958efbc8e300bb`  

Создание системных секций происходит в момент включения

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/company/settings/enable_integration` *(DEPRECATED)*
**Summary**: Установить настройку enable_integration  
**Operation ID**: `8d76b026fad521214b625ff476d3839b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/message_abuse_moderation`
**Summary**: Установить настройку message_abuse_moderation (модерация угроз в каналах)  
**Operation ID**: `19e7077da089ef58b176318667c2a206`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация угроз в каналах рабочей области (независимо от лексики). OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в каналах)  
**Operation ID**: `dca91a6d2f5a596cad9f1dafd58f4dc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация нежелательной лексики в каналах рабочей области. OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_moderation_apply_to_dm`
**Summary**: Применять модерацию к личным сообщениям (DM)  
**Operation ID**: `fdcc6db343756db66cf2f9becb71b0e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/company/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов рабочей области (дополняет встроенный)  
**Operation ID**: `3898635bef0bbace1b02881fe03e2cce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `PUT` `/company/settings/message_spam_moderation`
**Summary**: Установить настройку message_spam_moderation (модерация рекламы, контактов и ссылок в каналах)  
**Operation ID**: `5d87d1952a43fcb164a0a81e9e1c512e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация рекламы, контактов и ссылок в каналах рабочей области (независимо от лексики). OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в каналах)  
**Operation ID**: `109e6629857ed05cb38f8b51bc01e308`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Асинхронная ML-модерация токсичности/оскорблений в каналах рабочей области (Stage 2). OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании |

### `PUT` `/company/settings/notification_new_user_in_company` *(DEPRECATED)*
**Summary**: Установить настройку notification_new_user_in_company  
**Operation ID**: `166c47b2ac6c91d4da7e0a4deab167c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/view_contact_book_company` *(DEPRECATED)*
**Summary**: Установить настройку view_contact_book_company  
**Operation ID**: `e92e266e3562d20e60078e42a36426eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `DELETE` `/company/settings/wallpaper`
**Summary**: Снять обои компании (файл и пресет)  
**Operation ID**: `867ea9d08e7b4070594fef0cfadce004`  

Снимает активный файл и сбрасывает пресет; обои назначают только владелец и администратор

### `POST` `/company/settings/wallpaper`
**Summary**: Применить файл обоев компании  
**Operation ID**: `aa42e0bb4d26ae863c24afbbf9276e58`  

Применяет загруженный файл обоев ко всей компании. Файл должен быть загружен текущим пользователем; обои назначают только владелец и администратор

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/company/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев компании  
**Operation ID**: `7bc8c527b1ba682c3c674e53ceb4c6a0`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PUT` `/company/settings/who_can_archive_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `b3f35f20608125ee456d4822fb51e357`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать канал |

### `PUT` `/company/settings/who_can_archive_group` *(DEPRECATED)*
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `dd08e5e729f0892beb26b53278fefcf0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать группа |

### `PUT` `/company/settings/who_can_create_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_can_create_channel  
**Operation ID**: `343a77bafbf6fb894b9afee48e8ff440`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_can_create_group` *(DEPRECATED)*
**Summary**: Установить настройку who_can_create_group  
**Operation ID**: `aa11987c64610ce08f6251dcff6f4b78`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_can_invite_user` *(DEPRECATED)*
**Summary**: Установить настройку who_can_invite_user  
**Operation ID**: `3489a40275192fa11d949fa716004dfe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_write_message_in_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `26dc1720177bbcd3d59a571f7fb9e5ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может писать сообщения в канал |

### `GET` `/company/user`
**Summary**: Список участников компании  
**Operation ID**: `2958d41a0a8c72cbd4278d7c264e55bc`  

Возвращает список пользователей компании со структурой публичного профиля.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `q` | `query` | `string` | No | Строка поиска по нику, должности, логину, почте и дополнительным полям профиля |
| `company_id` | `query` | `integer` | No |  |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `status` | `query` | Array of `Ref: Types-User-Status` | Yes | Статус |
| `role` | `query` |  | No | Роль |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `POST` `/company/user`
**Summary**: Создание пользователя  
**Operation ID**: `7d859f342b33bacb0ce077cb01d0f960`  

Создание пользователя компании; возвращает его объект. Доступно для ADMIN|OWNER, иначе `COMPANY_0037`. На бесплатном тарифе недоступно — `COMPANY_0038`. Параметры принимаются и из query, и из тела запроса. Логин сотрудника выводится из адреса почты автоматически и наружу не задаётся.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. Нужен только для проверки прав. |
| `nickname` | `query` | `string` | Yes | Отображаемое имя: от 2 до 80 символов. Пустое значение — `COMPANY_0105`, значение вне диапазона длины — `COMPANY_0108`. |
| `email` | `query` | `string` | Yes | Email сотрудника: не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Формат: локал@домен.ТЛД, ТЛД 2–6 символов, кириллица допустима; адрес приводится к нижнему регистру. Невалидный адрес отбрасывается — `COMPANY_0041`. Из адреса автоматически выводится логин: часть до `@`, недопустимые символы заменяются на `_`; если результат короче 4 байт (для кириллицы порог вдвое меньше символов), логин генерируется заново молча. |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль (enum `Types-User-Role`): MEMBER, ADMIN, GUEST, MULTI_GUEST. OWNER недоступен — `COMPANY_0043`. Неизвестное значение — `COMPANY_0042`. MULTI_GUEST на бесплатном тарифе — `COMPANY_0044`. Для GUEST требуется ровно один корректный `subject_hash`, иначе `COMPANY_0048`. |
| `expire_at` | `query` | `integer` | No | Timestamp истечения доступа в секундах (UTC), только для GUEST/MULTI_GUEST. Ограничений по значению нет. |
| `subject_hash` | `query` | Array of `string` | No | UUID чатов-назначений, только для GUEST/MULTI_GUEST. Список передаётся через запятую одним параметром; элементы, не являющиеся UUID, молча выбрасываются. Обязателен ровно один элемент при role=GUEST — иначе `COMPANY_0048`. |

### `GET` `/company/user/count`
**Summary**: Возвращает кол-во участников  
**Operation ID**: `60db798bda8bba5ffb19da9c6169ab3f`  

Возвращает кол-во участников

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |

### `GET` `/company/user/guest/{hash}/chat`
**Summary**: Список чатов в которых состоит GUEST|MULTI_GUEST  
**Operation ID**: `bf619577c1ca8fcf99aecb7a54d4243a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `DELETE` `/company/user/{hash}`
**Summary**: Удаление пользователя  
**Operation ID**: `c9ec65e674aacbefad83d5f4caa0ee37`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `query` | `integer` | Yes |  |

### `PUT` `/company/user/{hash}`
**Summary**: Редактировать пользователя  
**Operation ID**: `4d070ca548b989211fdd510c6e149c8d`  

Редактирование профиля сотрудника компании владельцем или администратором; возвращает объект пользователя. На бесплатном тарифе (`FREE`) недоступно — `COMPANY_0029`. Изменяются только переданные поля; некорректное значение поля отбрасывается фильтром и поле просто не меняется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID пользователя. Пользователь должен относиться к компании, иначе `COMPANY_0025`. |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор компании (только для Organization/SuperOrg); по умолчанию — компания текущего пользователя. Пользователь должен принадлежать этой компании, иначе `COMPANY_0025`. |
| `email` | `body (multipart/form-data)` | `string` | No | Email сотрудника: не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Формат: локал@домен.ТЛД, ТЛД 2–6 символов, кириллица допустима; адрес приводится к нижнему регистру. Адрес, не прошедший проверку, молча игнорируется — поле не изменится, ошибки не будет. |
| `nickname` | `body (multipart/form-data)` | `string` | No | Отображаемое имя: от 2 до 80 символов. Значение короче 2 или длиннее 80 символов отклоняется — `COMPANY_0107`. |
| `job_position` | `body (multipart/form-data)` | `string` | No | Должность: не более 200 символов; значение длиннее не отклоняется, но сохраняется усечённым до 200. |
| `avatar` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки, полученный через GET /file/server/upload?server=USER_AVATAR и загруженный на файловый сервер. Несуществующий файл — `COMPANY_0153`. |

### `PUT` `/company/user/{hash}/expired`
**Summary**: Сменить время жизни для GUEST||MULTI_GUEST  
**Operation ID**: `7a65e7d55134b3bc71cf60f740e2bb3c`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |

### `PUT` `/company/user/{hash}/owner`
**Summary**: Сменить владельца  
**Operation ID**: `1783bff9cbb2bc2e99b28316188b9450`  

Доступен для OWNER. Сначала вызовете метод без указания code. Получите его на почту и вызовете метод второй раз с указанием code

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `code` | `body (multipart/form-data)` | `string` | No |  |

### `PUT` `/company/user/{hash}/role`
**Summary**: Сменить роль пользователя  
**Operation ID**: `6f616f274029573cf964e49bdeae8a29`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |
| `subject_hash` | `query` | Array of `string` | No | Только GUEST\|\|MULTI_GUEST |

---

<a id="tag-company-activity"></a>
## Tag: Company_Activity

### `GET` `/company/activity/export`
**Summary**: Выгрузка активности компании в CSV  
**Operation ID**: `097bab761cf6856a9db8e6e97988df43`  

CSV (RFC 4180, UTF-8 с BOM): колонки те же, что у выгрузки активности админки. Пустой период — окно по умолчанию, как в разделе «Активность».

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date_start` | `query` | `string` | No | Начало периода, Y-m-d (включительно) |
| `date_end` | `query` | `string` | No | Конец периода, Y-m-d (включительно) |

---

<a id="tag-company-invite"></a>
## Tag: Company_Invite

### `GET` `/company/invite`
**Summary**: Список приглашений пользователей в компанию  
**Operation ID**: `1df9768ff2540f87ee3d22b672a8ff08`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `POST` `/company/invite/link`
**Summary**: Создать пригласительную ссылку в компанию (на n+ человек)  
**Operation ID**: `9514572161741f3129c32d0055cf0533`  

Создает публичную ссылку с ограничением на кол-во регистраций<br> В ответ придет ссылка при переходе на неё будет редирект на сайт с параметрами `?code=_hash_&domain=_company_name_`

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `count` | `body (multipart/form-data)` | `integer` | No | Кол-во возможных регистраций по ссылке |
| `expired_at` | `body (multipart/form-data)` | `integer` | No | Срок жизни ссылки(дата вида timestamp) |

### `DELETE` `/company/invite/user/{hash}`
**Summary**: Удалить/Отменить приглашение на конкретного пользователя  
**Operation ID**: `a623536a7842e3e2194d5f704103a5c0`  

Выставляет expired_at=now(), открепляет профиль от учетки и помечает профиль DELETE

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |

### `POST` `/company/invite/user/{hash}/resend`
**Summary**: Отправить повторно приглашение на email  
**Operation ID**: `b15af7d6bb010269aad904fd595c6c8f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |

### `DELETE` `/company/invite/{hash}`
**Summary**: Удалить приглашение  
**Operation ID**: `4c88590377af9e64866ce61b43f81226`  

Для ссылки выставляет expired_at=now()

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор приглашения |

---

<a id="tag-company-settings"></a>
## Tag: Company_Settings

### `PUT` `/company/settings`
**Summary**: Настрокий компании  
**Operation ID**: `09d89b91ce6421b87d78bcaf878056c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `who_can_create_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_voice_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_voice_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_invite_user` | `body (multipart/form-data)` |  | No |  |
| `available_users_in_global_search` | `body (multipart/form-data)` |  | No |  |
| `notification_new_user_in_company` | `body (multipart/form-data)` |  | No |  |
| `view_contact_book_company` | `body (multipart/form-data)` |  | No |  |
| `view_contact_book_organization` | `body (multipart/form-data)` |  | No |  |
| `enable_integration` | `body (multipart/form-data)` |  | No |  |
| `who_write_message_in_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_archive_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_add_users_in_group_or_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_call_in_channel` | `body (multipart/form-data)` |  | No |  |
| `who_can_call_in_group` | `body (multipart/form-data)` |  | No |  |
| `who_can_create_team` | `body (multipart/form-data)` |  | No |  |
| `message_content_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_toxicity_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_spam_moderation` | `body (multipart/form-data)` |  | No |  |
| `message_abuse_moderation` | `body (multipart/form-data)` |  | No |  |
| `office_online_allowed` | `body (multipart/form-data)` | `boolean` | No |  |
| `disable_profile_decorations` | `body (multipart/form-data)` | `boolean` | No |  |
| `shared_cross_visibility` | `body (multipart/form-data)` | `boolean` | No |  |

### `GET` `/company/settings/automod`
**Summary**: Получить правила Автомода компании  
**Operation ID**: `b0c70fa329c125b16afd55c0f58dc412`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |

### `POST` `/company/settings/automod`
**Summary**: Создать правило Автомода компании  
**Operation ID**: `75da851462cc82c065dcb96e51711b2f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `DELETE` `/company/settings/automod/{rule_id}`
**Summary**: Удалить правило Автомода компании  
**Operation ID**: `29c8e314de34f095ebf96fea149850f7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `GET` `/company/settings/automod/{rule_id}`
**Summary**: Получить правило Автомода компании  
**Operation ID**: `2a71811bc5c5ecff745c1d7d4b16fd7f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |

### `PATCH` `/company/settings/automod/{rule_id}`
**Summary**: Изменить правило Автомода компании  
**Operation ID**: `4530915f92f27abcd3e5cb3116b74b21`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Числовой ID компании. Если параметр опущен, используется компания текущего пользователя. |
| `rule_id` | `path` | `string` | Yes | UUID правила Автомода внутри выбранного сервера или компании. |
| `name` | `body (application/json)` | `string` | No | Название правила в настройках Автомода. |
| `type` | `body (application/json)` | `string` | No | Условие срабатывания. KEYWORD — стоп-слова и регулярные выражения, SPAM — спам, PROFANITY — встроенный словарь. Тип задаётся при создании. На сервер или компанию доступно до шести правил KEYWORD и по одному правилу каждого другого типа. |
| `action` | `body (application/json)` | `string` | No | Действие при срабатывании. BLOCK — блокировать отправку или редактирование сообщения. MASK — заменить совпавшие слова звёздочками. MASK доступно для PROFANITY. |
| `settings` | `body (application/json)` | `object` | No | Параметры правила. Для SPAM и PROFANITY используется пустой объект. |
| `custom_message` | `body (application/json)` | `string` | No | Необязательное пояснение для действия BLOCK. Сервер передаёт этот текст в error.message при отклонении сообщения. Пустая строка очищает сохранённое пояснение. |
| `enabled` | `body (application/json)` | `boolean` | No | Признак включённого правила. При создании по умолчанию false. |
| `exempt_roles` | `body (application/json)` | Array of `string` | No | Роли, для которых правило пропускается. Для Арены указываются UUID ролей сервера. Для компании — OWNER, ADMIN, MEMBER, GUEST или MULTI_GUEST. При создании список по умолчанию пуст. |
| `exempt_channels` | `body (application/json)` | Array of `string` | No | UUID каналов, для которых правило пропускается. Исключение канала действует и в его тредах. При создании список по умолчанию пуст. |

### `PUT` `/company/settings/available_users_in_global_search` *(DEPRECATED)*
**Summary**: Установить настройку available_users_in_global_search  
**Operation ID**: `eb1e600e23fb8ffef72b25c8890192d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/company_section` *(DEPRECATED)*
**Summary**: Установить настройку company_section  
**Operation ID**: `5dd413da14c48dee65958efbc8e300bb`  

Создание системных секций происходит в момент включения

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/company/settings/enable_integration` *(DEPRECATED)*
**Summary**: Установить настройку enable_integration  
**Operation ID**: `8d76b026fad521214b625ff476d3839b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/message_abuse_moderation`
**Summary**: Установить настройку message_abuse_moderation (модерация угроз в каналах)  
**Operation ID**: `19e7077da089ef58b176318667c2a206`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация угроз в каналах рабочей области (независимо от лексики). OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в каналах)  
**Operation ID**: `dca91a6d2f5a596cad9f1dafd58f4dc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация нежелательной лексики в каналах рабочей области. OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_moderation_apply_to_dm`
**Summary**: Применять модерацию к личным сообщениям (DM)  
**Operation ID**: `fdcc6db343756db66cf2f9becb71b0e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `PUT` `/company/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов рабочей области (дополняет встроенный)  
**Operation ID**: `3898635bef0bbace1b02881fe03e2cce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `PUT` `/company/settings/message_spam_moderation`
**Summary**: Установить настройку message_spam_moderation (модерация рекламы, контактов и ссылок в каналах)  
**Operation ID**: `5d87d1952a43fcb164a0a81e9e1c512e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Модерация рекламы, контактов и ссылок в каналах рабочей области (независимо от лексики). OFF - нет модерации, BLOCK - создание сообщения блокируется |

### `PUT` `/company/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в каналах)  
**Operation ID**: `109e6629857ed05cb38f8b51bc01e308`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Асинхронная ML-модерация токсичности/оскорблений в каналах рабочей области (Stage 2). OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании |

### `PUT` `/company/settings/notification_new_user_in_company` *(DEPRECATED)*
**Summary**: Установить настройку notification_new_user_in_company  
**Operation ID**: `166c47b2ac6c91d4da7e0a4deab167c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/view_contact_book_company` *(DEPRECATED)*
**Summary**: Установить настройку view_contact_book_company  
**Operation ID**: `e92e266e3562d20e60078e42a36426eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `DELETE` `/company/settings/wallpaper`
**Summary**: Снять обои компании (файл и пресет)  
**Operation ID**: `867ea9d08e7b4070594fef0cfadce004`  

Снимает активный файл и сбрасывает пресет; обои назначают только владелец и администратор

### `POST` `/company/settings/wallpaper`
**Summary**: Применить файл обоев компании  
**Operation ID**: `aa42e0bb4d26ae863c24afbbf9276e58`  

Применяет загруженный файл обоев ко всей компании. Файл должен быть загружен текущим пользователем; обои назначают только владелец и администратор

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/company/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев компании  
**Operation ID**: `7bc8c527b1ba682c3c674e53ceb4c6a0`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PUT` `/company/settings/who_can_archive_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `b3f35f20608125ee456d4822fb51e357`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать канал |

### `PUT` `/company/settings/who_can_archive_group` *(DEPRECATED)*
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `dd08e5e729f0892beb26b53278fefcf0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может архивировать группа |

### `PUT` `/company/settings/who_can_create_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_can_create_channel  
**Operation ID**: `343a77bafbf6fb894b9afee48e8ff440`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_can_create_group` *(DEPRECATED)*
**Summary**: Установить настройку who_can_create_group  
**Operation ID**: `aa11987c64610ce08f6251dcff6f4b78`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_can_invite_user` *(DEPRECATED)*
**Summary**: Установить настройку who_can_invite_user  
**Operation ID**: `3489a40275192fa11d949fa716004dfe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/company/settings/who_write_message_in_channel` *(DEPRECATED)*
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `26dc1720177bbcd3d59a571f7fb9e5ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Кто может писать сообщения в канал |

---

<a id="tag-company-user"></a>
## Tag: Company_User

### `GET` `/company/user`
**Summary**: Список участников компании  
**Operation ID**: `2958d41a0a8c72cbd4278d7c264e55bc`  

Возвращает список пользователей компании со структурой публичного профиля.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `q` | `query` | `string` | No | Строка поиска по нику, должности, логину, почте и дополнительным полям профиля |
| `company_id` | `query` | `integer` | No |  |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `status` | `query` | Array of `Ref: Types-User-Status` | Yes | Статус |
| `role` | `query` |  | No | Роль |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `POST` `/company/user`
**Summary**: Создание пользователя  
**Operation ID**: `7d859f342b33bacb0ce077cb01d0f960`  

Создание пользователя компании; возвращает его объект. Доступно для ADMIN|OWNER, иначе `COMPANY_0037`. На бесплатном тарифе недоступно — `COMPANY_0038`. Параметры принимаются и из query, и из тела запроса. Логин сотрудника выводится из адреса почты автоматически и наружу не задаётся.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. Нужен только для проверки прав. |
| `nickname` | `query` | `string` | Yes | Отображаемое имя: от 2 до 80 символов. Пустое значение — `COMPANY_0105`, значение вне диапазона длины — `COMPANY_0108`. |
| `email` | `query` | `string` | Yes | Email сотрудника: не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Формат: локал@домен.ТЛД, ТЛД 2–6 символов, кириллица допустима; адрес приводится к нижнему регистру. Невалидный адрес отбрасывается — `COMPANY_0041`. Из адреса автоматически выводится логин: часть до `@`, недопустимые символы заменяются на `_`; если результат короче 4 байт (для кириллицы порог вдвое меньше символов), логин генерируется заново молча. |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль (enum `Types-User-Role`): MEMBER, ADMIN, GUEST, MULTI_GUEST. OWNER недоступен — `COMPANY_0043`. Неизвестное значение — `COMPANY_0042`. MULTI_GUEST на бесплатном тарифе — `COMPANY_0044`. Для GUEST требуется ровно один корректный `subject_hash`, иначе `COMPANY_0048`. |
| `expire_at` | `query` | `integer` | No | Timestamp истечения доступа в секундах (UTC), только для GUEST/MULTI_GUEST. Ограничений по значению нет. |
| `subject_hash` | `query` | Array of `string` | No | UUID чатов-назначений, только для GUEST/MULTI_GUEST. Список передаётся через запятую одним параметром; элементы, не являющиеся UUID, молча выбрасываются. Обязателен ровно один элемент при role=GUEST — иначе `COMPANY_0048`. |

### `GET` `/company/user/count`
**Summary**: Возвращает кол-во участников  
**Operation ID**: `60db798bda8bba5ffb19da9c6169ab3f`  

Возвращает кол-во участников

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |

### `GET` `/company/user/guest/{hash}/chat`
**Summary**: Список чатов в которых состоит GUEST|MULTI_GUEST  
**Operation ID**: `bf619577c1ca8fcf99aecb7a54d4243a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `DELETE` `/company/user/{hash}`
**Summary**: Удаление пользователя  
**Operation ID**: `c9ec65e674aacbefad83d5f4caa0ee37`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `query` | `integer` | Yes |  |

### `PUT` `/company/user/{hash}`
**Summary**: Редактировать пользователя  
**Operation ID**: `4d070ca548b989211fdd510c6e149c8d`  

Редактирование профиля сотрудника компании владельцем или администратором; возвращает объект пользователя. На бесплатном тарифе (`FREE`) недоступно — `COMPANY_0029`. Изменяются только переданные поля; некорректное значение поля отбрасывается фильтром и поле просто не меняется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID пользователя. Пользователь должен относиться к компании, иначе `COMPANY_0025`. |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор компании (только для Organization/SuperOrg); по умолчанию — компания текущего пользователя. Пользователь должен принадлежать этой компании, иначе `COMPANY_0025`. |
| `email` | `body (multipart/form-data)` | `string` | No | Email сотрудника: не более 255 символов; значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500) вместо 4xx. Формат: локал@домен.ТЛД, ТЛД 2–6 символов, кириллица допустима; адрес приводится к нижнему регистру. Адрес, не прошедший проверку, молча игнорируется — поле не изменится, ошибки не будет. |
| `nickname` | `body (multipart/form-data)` | `string` | No | Отображаемое имя: от 2 до 80 символов. Значение короче 2 или длиннее 80 символов отклоняется — `COMPANY_0107`. |
| `job_position` | `body (multipart/form-data)` | `string` | No | Должность: не более 200 символов; значение длиннее не отклоняется, но сохраняется усечённым до 200. |
| `avatar` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки, полученный через GET /file/server/upload?server=USER_AVATAR и загруженный на файловый сервер. Несуществующий файл — `COMPANY_0153`. |

### `PUT` `/company/user/{hash}/expired`
**Summary**: Сменить время жизни для GUEST||MULTI_GUEST  
**Operation ID**: `7a65e7d55134b3bc71cf60f740e2bb3c`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |

### `PUT` `/company/user/{hash}/owner`
**Summary**: Сменить владельца  
**Operation ID**: `1783bff9cbb2bc2e99b28316188b9450`  

Доступен для OWNER. Сначала вызовете метод без указания code. Получите его на почту и вызовете метод второй раз с указанием code

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `body (multipart/form-data)` | `integer` | No |  |
| `code` | `body (multipart/form-data)` | `string` | No |  |

### `PUT` `/company/user/{hash}/role`
**Summary**: Сменить роль пользователя  
**Operation ID**: `6f616f274029573cf964e49bdeae8a29`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |
| `subject_hash` | `query` | Array of `string` | No | Только GUEST\|\|MULTI_GUEST |

---

<a id="tag-company-user-profile"></a>
## Tag: Company_User_Profile

### `PATCH` `/company/user/profile/blocks/{block_key}`
**Summary**: Обновление блока профиля компании  
**Operation ID**: `5fc529e5849f1f56ff5b7327254a457f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `block_key` | `path` | `string` | Yes |  |
| `name` | `body (multipart/form-data)` | `string` | No | Новое название блока, не более 80 символов; пустое значение возвращает блоку название по умолчанию |

### `POST` `/company/user/profile/blocks/{block_key}/fields`
**Summary**: Создание кастомного поля профиля компании  
**Operation ID**: `da8b8aa7ff1997ce07e2269debf9bd73`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `block_key` | `path` | `string` | Yes | Ключ блока для создания поля |
| `type` | `body (multipart/form-data)` | `string` | No | Тип поля (text/link/date) |
| `label` | `body (multipart/form-data)` | `string` | No | Название поля, не более 80 символов |
| `placeholder` | `body (multipart/form-data)` | `string` | No | Плейсхолдер для поля, не более 120 символов |
| `searchable` | `body (multipart/form-data)` | `boolean` | No | Доступно ли для поиска |
| `data_source` | `body (multipart/form-data)` | `string` | No | Источник данных (USER/API/ANY) |

### `PUT` `/company/user/profile/blocks/{block_key}/fields/order`
**Summary**: Изменение порядка полей профиля компании  
**Operation ID**: `671e2578cea2473c956179d3174c184d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `block_key` | `path` | `string` | Yes | Ключ блока для изменения порядка полей |
| `field_ids` | `body (multipart/form-data)` | Array of `string` | No | Массив ID полей в новом порядке |

### `DELETE` `/company/user/profile/fields/{field_id}`
**Summary**: Удаление поля профиля компании  
**Operation ID**: `eaa7c05c1dfbeb34c92333dbb6b204e2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `field_id` | `path` | `string` | Yes |  |

### `PATCH` `/company/user/profile/fields/{field_id}`
**Summary**: Обновление поля профиля компании  
**Operation ID**: `92ce49b9c1f1d16fedd98f48ba860a39`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `field_id` | `path` | `string` | Yes |  |
| `label` | `body (multipart/form-data)` | `string` | No | Новое название поля, не более 80 символов |
| `placeholder` | `body (multipart/form-data)` | `string` | No | Плейсхолдер для поля, не более 120 символов |
| `enabled` | `body (multipart/form-data)` | `boolean` | No | Включено ли поле |
| `searchable` | `body (multipart/form-data)` | `boolean` | No | Доступно ли для поиска |
| `data_source` | `body (multipart/form-data)` | `string` | No | Источник данных (USER/API/ANY) |

### `GET` `/company/user/profile/schema`
**Summary**: Схема профиля компании  
**Operation ID**: `10c1b340f2ae59c780a9408d3daacea4`  

Полная схема: блоки + поля с текущими значениями и флагами «что можно менять»

### `PUT` `/company/user/{hash}/profile/field`
**Summary**: Запись значения поля профиля пользователя по external_id  
**Operation ID**: `c4a7885bfac017552d7b465790f59388`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Hash пользователя |
| `field` | `body (multipart/form-data)` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Значение поля, не более 200 символов (для TEXT и LINK). Пустая строка или null — очистить поле |

---

<a id="tag-decoration"></a>
## Tag: Decoration

### `GET` `/decoration/catalog`
**Summary**: Каталог  
**Operation ID**: `0ccf7d2c27d15ffc147a2c2c1aa6b06c`  

Отдаёт каталог украшений целиком; поддерживается If-None-Match по содержимому каталога

### `POST` `/decoration/{hash}/equip`
**Summary**: Надеть украшение  
**Operation ID**: `96779e5f14cb9913142f9b9366845d26`  

Надевает украшение из каталога; слот определяется самой позицией (kind)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/decoration/{kind}`
**Summary**: Снять украшение  
**Operation ID**: `e0d9b3f7128e700a5ae5e7af37d4d77d`  

Снимает украшение из слота; доступно всегда, в том числе на бесплатном тарифе

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `kind` | `path` | `Ref: Types-Decoration-Kind` | Yes |  |

---

<a id="tag-file"></a>
## Tag: File

### `POST` `/file/generate_photo`
**Summary**: Генерация изображения на основе YandexART (возвращает base64)  
**Operation ID**: `fceef83f7d43828a26d0da59cdca5eaa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `text` | `body (multipart/form-data)` | `string` | Yes |  |

### `GET` `/file/server/upload`
**Summary**: Получение уникального URL для загрузки файла/аватарки  
**Operation ID**: `3003043f0d6c8736bf60ba175b88b507`  

Данный метод возвращает URL по которому вы можете произвести загрузку файла<br> Для загрузки файла авторизация не нужна, ссылка одноразовая и позволяет загрузить только 1 файл<br> Список ошибок данного метода:<br> FILE_0001 - Incorrect server<br> FILE_0002 - empty data<br> FILE_0003 - not response server<br> FILE_0004 - incorrect data server<br> FILE_0005 - not response server<br> FILE_0006 - incorrect data server<br> <br><br> Список ошибок файлового сервера:<br> FILE_0000 - ERROR SERVER<br> FILE_0001 - no auth<br> FILE_0002 - incorrect key<br> FILE_0003 - no upload file<br> FILE_0004 - file not save<br> FILE_0005 - create archive<br> FILE_0006 - file list in null<br> FILE_0007 - not found in storage<br> FILE_0008 - incorrect<br> FILE_0009 - only jpeg or png or webp<br> FILE_0010 - Create new scratch file from selection<br> FILE_0011 - error save image<br> FILE_0012 - not found bucket<br> FILE_0013 - not found endpoint<br> FILE_0014 - not response server api<br> FILE_0015 - not save s3<br> FILE_0016 - not found file<br> FILE_0017 - limit size<br> FILE_0018 - error chunk combine<br> FILE_0019 - incorrect file<br> FILE_0020 - not found name<br> FILE_0021 - not access to gif<br> FILE_0022 - limit size anim<br> FILE_0023 - limit width or height anim<br> FILE_0024 - disable anim webp<br> FILE_0025 - is empty<br> Example: https://storage.lenzaos.com/upload/upload.html

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |
| `sheet_id` | `query` | `string` | No | Хэш листа раздела storage (Только при server=STORAGE) |
| `sticker_id` | `query` | `string` | No | Хэш стикер пака (Только при server=STICKER) |

### `GET` `/file/{hash}/voice_to_text`
**Summary**: Отправить файл на преобразование  
**Operation ID**: `6e8d8f721d3e0d60a33ea544f8237cfd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `server` | `body (multipart/form-data)` | `string` | Yes | Сервер хранения файлов |

---

<a id="tag-folder"></a>
## Tag: Folder

### `POST` `/folder`
**Summary**: Добавление папки  
**Operation ID**: `daed5b7c85a0ffdee14bef32fd868111`  

Создаёт папку для закладок в чате и возвращает её объект (с количеством закладок). Все параметры передаются в query. При успехе участникам чата рассылается событие `chat-folder-add`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | UUID чата, в котором создаётся папка. Чат должен быть доступен текущему пользователю и в нём должно быть разрешено писать сообщения. |
| `title` | `query` | `string` | Yes | Наименование папки: 1–255 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Значение обрезается по краям, HTML-теги удаляются; пустое значение запрещено — `FOLDER_0002`. |
| `sort` | `query` | `number` | No | Позиция сортировки папок в чате. Не передано или 0 — берётся максимум по чату плюс 1, а если папок нет — 500. |

### `GET` `/folder/chat/{hash}`
**Summary**: Список папок по чату  
**Operation ID**: `5bfbde57f55157ecad051806e43e4cbe`  

Список папок чата (ранее поле folders в /chat/get)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `DELETE` `/folder/{hash}`
**Summary**: Удаление папки  
**Operation ID**: `d3b1ca5f867987a75f82b876f12f082a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/folder/{hash}/sort`
**Summary**: Сортировка  
**Operation ID**: `b775109033dd261506cfa22641e35f5d`  

Меняет позицию папки в списке и возвращает `true`. При успехе участникам чата рассылается событие `chat-folder-change-sort`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID папки. |
| `sort` | `query` | `number` | No | Новая позиция сортировки папки. Ограничений по значению нет. Не передано или 0 — сохраняется 500. |

### `PUT` `/folder/{hash}/title`
**Summary**: Назначение нового заголовка папки  
**Operation ID**: `2673f55ec999d0702b5b28e0e8431f80`  

Меняет заголовок папки и возвращает `true`. Все параметры передаются в query. При успехе участникам чата рассылается событие `chat-folder-change-name`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID папки. |
| `title` | `query` | `string` | Yes | Новый заголовок папки: 1–255 символов. Значение длиннее не отсекается: запрос завершается ошибкой сервера (500) вместо 4xx. Значение обрезается по краям, HTML-теги удаляются; пустое значение запрещено — `FOLDER_0012`. |

---

<a id="tag-gif"></a>
## Tag: Gif

### `GET` `/gif/popular`
**Summary**: Популярные GIF и стикеры  
**Operation ID**: `7563e4b9a0c4f82ec10c1c9640aa32b1`  

Популярный контент gifs.ru сейчас (прокси featured). При недоступности upstream возвращает пустой `items` без ошибки.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No | Курсор пагинации из `next` предыдущего ответа |
| `limit` | `query` | `integer` | No | Размер страницы, max 50 |
| `type` | `query` | `string` | No | Тип контента: `gif` (по умолчанию) или `sticker` |

### `GET` `/gif/recent`
**Summary**: Недавние GIF и стикеры  
**Operation ID**: `a957678644f376f08927b163fca3965e`  

Последние отправленные пользователем гифки и стикеры gifs.ru — общий список, не более 50 записей. Записывается автоматически при отправке сообщения с контентом gifs.ru.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No | Смещение |
| `limit` | `query` | `integer` | No | Размер страницы, max 50 (в списке хранится не более 50 записей) |

### `GET` `/gif/search`
**Summary**: Поиск GIF и стикеров  
**Operation ID**: `574965186106abb07ab4f07ed64ab84d`  

Поиск контента gifs.ru (прокси). При недоступности upstream возвращает пустой `items` без ошибки.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No | Поисковый запрос, до 100 символов. Варианты через запятую ищутся как «или» |
| `offset` | `query` | `integer` | No | Курсор пагинации из `next` предыдущего ответа |
| `limit` | `query` | `integer` | No | Размер страницы, max 50 |
| `type` | `query` | `string` | No | Тип контента: `gif` (по умолчанию) или `sticker` |

---

<a id="tag-integration"></a>
## Tag: Integration

### `GET` `/integration`
**Summary**: Список управляемых интеграций  
**Operation ID**: `2750202c9efea4976550b7acd20d4181`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `my` | `query` | `boolean` | No | Возвращать только интеграции, где текущий пользователь является создателем |

### `POST` `/integration`
**Summary**: Создание интеграция  
**Operation ID**: `c50d2ca3d64b519fd03d1419aa66017f`  

Создаёт интеграцию и возвращает `id`, `title` и `token` для обращений к ней. Поле `visibility` при создании не используется: видимость определяется автоматически — `COMPANY`, если пользователь состоит в компании, и `NONE` иначе. `title` обязателен при любом типе, кроме `WORK`. Для `WEBHOOK` действует лимит активных ботов на пользователя (`INTEGRATION_0053`); в Arena бесплатным пользователям создание разрешено (флаг `ARENA_FREE_BOT_CREATION_ENABLED`).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование интеграции: 1–99 символов. Лимит считается в байтах, а не в символах: для кириллицы (2 байта на символ) фактический предел — около 49 символов. Пустое или слишком длинное значение — `INTEGRATION_0007`; ограничение длины действует только при типе, отличном от `WORK`. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание интеграции. Ограничений по длине нет. |
| `name` | `body (multipart/form-data)` | `string` | No | Отображаемое имя бота: не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое значение молча игнорируется. |
| `type` | `body (multipart/form-data)` | `string` | Yes | Тип интеграции, обязателен: нераспознанное значение — `INTEGRATION_0004`. Публично доступен только `WEBHOOK`; `WORK` и `STREAM` тоже принимаются, но для них не действуют тарифные ограничения и проверка `title`. |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки после метода загрузки. Ограничений по длине нет. |
| `visibility` | `body (multipart/form-data)` |  | No |  |
| `add_owner_to_chat` | `body (multipart/form-data)` | `boolean` | No | Добавлять владельца в созданный чат. По умолчанию — да. |

### `GET` `/integration/bot/{user_hash}`
**Summary**: Информация о интеграции по id бота  
**Operation ID**: `a98642931b6a50ebaec0147a65e4260f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes | Идентификатор |

### `GET` `/integration/chat/available`
**Summary**: Список чатов в которые можно добавить бота  
**Operation ID**: `5d74390077bd41e434da582a25f5c799`  

### `GET` `/integration/chat/{hash}`
**Summary**: Список интеграций чата  
**Operation ID**: `951dc2e3e3c7ecb7f317d4a8e6cc627a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/integration/install`
**Summary**: Установленные  
**Operation ID**: `b291d304418d53701f23672bf24b58f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Список ботов, установленных на сервер Arena: возвращаются только серверные установки, поле `scope` у элемента — `arena`. Требует право управления сервером, иначе список пуст. Без параметра — личный и корпоративный список (`scope`: `personal` \| `company`). |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `POST` `/integration/install`
**Summary**: Установить  
**Operation ID**: `d477756c2f9c887fd2d79e2b68aa2b5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя(Бота) |
| `subject_hash` | `body (multipart/form-data)` | `string` | No | Без указания создаст приватный чат. Для чатов Arena не используется — бот устанавливается на сервер через `arena_id` (`INTEGRATION_0054`). |
| `arena_id` | `body (multipart/form-data)` | `string` | No | Установка бота на сервер Arena. Бот становится участником сервера и входит во все открытые чаты согласно своей роли; требуется право управления сервером. Ошибки: `INTEGRATION_0055` — нет прав на сервер, `INTEGRATION_0056` — бот не смог войти на сервер, `INTEGRATION_0057` — конфликт установки. |

### `GET` `/integration/install/available`
**Summary**: Доступно к установке  
**Operation ID**: `22bfd57f98651080d68a7163fae63d84`  

### `DELETE` `/integration/install/user/{user_hash}/arena/{arena_id}`
**Summary**: Удалить установку с сервера Arena  
**Operation ID**: `7884ea793d1a9caa141ba46077e8b77f`  

Бот выходит с сервера и удаляется из всех чатов сервера; установка снимается целиком.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes | Идентификатор пользователя(Бота) |
| `arena_id` | `path` | `string` | Yes | Идентификатор сервера Arena |

### `DELETE` `/integration/install/user/{user_hash}/chat/{chat_hash}`
**Summary**: Удалить  
**Operation ID**: `92bf1e8772db948f87419ec82a985535`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |

### `DELETE` `/integration/{hash}`
**Summary**: Удаление интеграции  
**Operation ID**: `d21b26d25874bdadf823ebd7567d63a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `PATCH` `/integration/{hash}`
**Summary**: Редактирование  
**Operation ID**: `4869d7eff619e12471cd997506685373`  

Обновляет только переданные поля (отсутствующие или `null` остаются без изменений) и возвращает объект интеграции. Ограничений по длине в PATCH нет ни для одного поля, в отличие от `POST /integration`. Нераспознанное значение `visibility` молча заменяется значением по умолчанию.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID интеграции. |
| `title` | `body (multipart/form-data)` | `string` | No | Новое наименование интеграции: не более 255 символов. Значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500). Пустая строка очищает наименование. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание интеграции. Ограничений по длине нет. Пустая строка очищает описание. |
| `name` | `body (multipart/form-data)` | `string` | No | Отображаемое имя бота: не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое значение молча игнорируется: имя остаётся прежним. |
| `login` | `body (multipart/form-data)` | `string` | No | Логин бота: строчные латинские буквы, цифры и `_`, минимум 4 символа, максимум 1000 символов. Значение нормализуется, а не отклоняется: часть после `@` отбрасывается, регистр приводится к нижнему, недопустимые символы заменяются на `_`. Если после нормализации осталось меньше 4 символов или логин занят — `INTEGRATION_0042`. |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки после метода загрузки. Ограничений по длине нет. Пустая строка удаляет аватар. |
| `banner_id` | `body (multipart/form-data)` | `string` | No | UUID загруженного баннера. Пустая строка снимает баннер. Отсутствующее поле или null оставляет баннер без изменений. В ответе доступен объект banner или null. |
| `external_history_enabled` | `body (multipart/form-data)` | `boolean` | No | Включить внешнюю историю сообщений интеграции. Не передано — значение остаётся прежним. |
| `add_owner_to_chat` | `body (multipart/form-data)` | `boolean` | No | Добавлять владельца в созданный чат. Не передано — значение остаётся прежним. |
| `external_url` | `body (multipart/form-data)` | `string` | No | Внешний URL интеграции: не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Проверяется только валидность URL, схема не ограничена `http`/`https` — иначе `INTEGRATION_0032`. Пустая строка сбрасывает адрес. |
| `external_commands` | `body (multipart/form-data)` | Array of `string` | No | Внешние команды интеграции: каждая — слэш и строчные латинские буквы, например `/test`. Количество команд не ограничено. Команды, не подходящие под шаблон (цифры, дефис, заглавные, кириллица), отбрасываются молча, без ошибки. Непустой список ограничивает и доставку: исходящее событие создаётся только для сообщений, начинающихся с одной из команд; пустой список — доставляются все сообщения чатов с ботом. |
| `visibility` | `body (multipart/form-data)` |  | No |  |

### `PUT` `/integration/{hash}` *(DEPRECATED)*
**Summary**: Редактирование интеграции  
**Operation ID**: `4854e76b972b609bd469b817b75de4a7`  

Устаревает 08.06.2026, вместо него — `PATCH /integration/{hash}`. Обновляет только переданные поля (отсутствующие или `null` остаются без изменений) и возвращает объект интеграции. Ограничений по длине в PUT нет ни для одного поля, в отличие от `POST /integration`. Нераспознанное значение `visibility` молча заменяется значением по умолчанию.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID интеграции. |
| `title` | `body (multipart/form-data)` | `string` | No | Новое наименование интеграции: не более 255 символов. Значение длиннее не отклоняется на уровне API, а приводит к ошибке сервера (HTTP 500). Пустая строка очищает наименование. |
| `description` | `body (multipart/form-data)` | `string` | No | Описание интеграции. Ограничений по длине нет. Пустая строка очищает описание. |
| `name` | `body (multipart/form-data)` | `string` | No | Отображаемое имя бота: не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое значение молча игнорируется: имя остаётся прежним. |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки после метода загрузки. Ограничений по длине нет. |
| `external_history_enabled` | `body (multipart/form-data)` | `boolean` | No | Включить внешнюю историю сообщений интеграции. Не передано — значение остаётся прежним. |
| `add_owner_to_chat` | `body (multipart/form-data)` | `boolean` | No | Добавлять владельца в созданный чат. Не передано — значение остаётся прежним. |
| `external_url` | `body (multipart/form-data)` | `string` | No | Внешний URL интеграции: не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Проверяется только валидность URL, схема не ограничена `http`/`https` — иначе `INTEGRATION_0032`. Пустая строка сбрасывает адрес. |
| `external_commands` | `body (multipart/form-data)` | Array of `string` | No | Внешние команды интеграции: каждая — слэш и строчные латинские буквы, например `/test`. Количество команд не ограничено. Команды, не подходящие под шаблон (цифры, дефис, заглавные, кириллица), отбрасываются молча, без ошибки. Непустой список ограничивает и доставку: исходящее событие создаётся только для сообщений, начинающихся с одной из команд; пустой список — доставляются все сообщения чатов с ботом. |
| `visibility` | `body (multipart/form-data)` |  | No |  |

### `GET` `/integration/{hash}/chat`
**Summary**: Список чатов где есть интеграция  
**Operation ID**: `f632faf0f7ec95ac43a8a831273cd8d8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `type` | `query` | Array of `string` | No | Тип чата |

### `PUT` `/integration/{hash}/new_token`
**Summary**: Генерация нового токена  
**Operation ID**: `be0cef89bcea867d9e75a1d5f4a868f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

---

<a id="tag-integration-install"></a>
## Tag: Integration_Install

### `GET` `/integration/install`
**Summary**: Установленные  
**Operation ID**: `b291d304418d53701f23672bf24b58f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Список ботов, установленных на сервер Arena: возвращаются только серверные установки, поле `scope` у элемента — `arena`. Требует право управления сервером, иначе список пуст. Без параметра — личный и корпоративный список (`scope`: `personal` \| `company`). |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `POST` `/integration/install`
**Summary**: Установить  
**Operation ID**: `d477756c2f9c887fd2d79e2b68aa2b5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя(Бота) |
| `subject_hash` | `body (multipart/form-data)` | `string` | No | Без указания создаст приватный чат. Для чатов Arena не используется — бот устанавливается на сервер через `arena_id` (`INTEGRATION_0054`). |
| `arena_id` | `body (multipart/form-data)` | `string` | No | Установка бота на сервер Arena. Бот становится участником сервера и входит во все открытые чаты согласно своей роли; требуется право управления сервером. Ошибки: `INTEGRATION_0055` — нет прав на сервер, `INTEGRATION_0056` — бот не смог войти на сервер, `INTEGRATION_0057` — конфликт установки. |

### `GET` `/integration/install/available`
**Summary**: Доступно к установке  
**Operation ID**: `22bfd57f98651080d68a7163fae63d84`  

### `DELETE` `/integration/install/user/{user_hash}/arena/{arena_id}`
**Summary**: Удалить установку с сервера Arena  
**Operation ID**: `7884ea793d1a9caa141ba46077e8b77f`  

Бот выходит с сервера и удаляется из всех чатов сервера; установка снимается целиком.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes | Идентификатор пользователя(Бота) |
| `arena_id` | `path` | `string` | Yes | Идентификатор сервера Arena |

### `DELETE` `/integration/install/user/{user_hash}/chat/{chat_hash}`
**Summary**: Удалить  
**Operation ID**: `92bf1e8772db948f87419ec82a985535`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |

---

<a id="tag-integration-webhook"></a>
## Tag: Integration_Webhook

### `POST` `/integration/webhook/{token_webhook}`
**Summary**: Ссылка для WebHook (прямая)  
**Operation ID**: `f80757bcfe06778d03377e6f6f4b40b5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes | Уникальный хэш бота |
| `chat_id` | `body (multipart/form-data)` | `string` | No | Чат |
| `message` | `body (multipart/form-data)` | `string` | No | Сообщение |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | Файлы |
| `priority` | `body (multipart/form-data)` | `string` | No | Приоритет сообщения: normal (по умолчанию) \| low — без звука (доставка и пуш без звука) \| critical. Критическое пробивает тишину у адресатов с включённой настройкой «критические — даже в тишине». |

### `GET` `/integration/webhook/{token_webhook}/file/server`
**Summary**: Получение ссылки для загрузки файла  
**Operation ID**: `415596223681ad299292bbc19ce44452`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |

### `PATCH` `/integration/webhook/{token_webhook}/message/{hash}`
**Summary**: Редактировать сообщение  
**Operation ID**: `74e80afae5a61ec27fd61880fda12849`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `hash` | `path` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No |  |

### `GET` `/integration/webhook/{token_webhook}/updates`
**Summary**: Получение событий  
**Operation ID**: `eabd82072e08d327f8c95c7da63c7e2a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `limit` | `query` | `integer` | No |  |

### `DELETE` `/integration/webhook/{token_webhook}/updates/{hash}`
**Summary**: Удаление события  
**Operation ID**: `3aba11cdc3b271e460f5c8a447be9566`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-jwks"></a>
## Tag: Jwks

### `GET` `/jwks/centrifugo.json`
**Operation ID**: `2a0e6972c2be54ccabc00c1dc00d71e3`  

JWKS (JSON Web Key Set) для Centrifugo. Все версии публичных ключей.

---

<a id="tag-link"></a>
## Tag: Link

### `POST` `/link`
**Summary**: Создание ссылки  
**Operation ID**: `bcfdb763d8b23d7595318ff283fd9acd`  

Создает объект ссылки с превью и мета данными

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `url` | `query` | `string` | No | https://example.com |

### `GET` `/link/chat/{hash}/last`
**Summary**: Последние ссылки добавленные в чат  
**Operation ID**: `4e4d37d85d5da432c78975aef07e7c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `limit` | `query` | `integer` | No | Max 10 |

### `GET` `/link/thumb`
**Summary**: Картинка превью ссылки  
**Operation ID**: `96d7a3cdda8caa94aa21b19ce8b2ae5d`  

Адрес приходит готовым в поле thumb_url ссылки; собирать его на клиенте не нужно. Подпись ограничена по времени: просроченный адрес не отдаётся, thumb_url обновляется при чтении ссылки.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `u` | `query` | `string` | Yes |  |
| `e` | `query` | `integer` | Yes | Дедлайн действия подписи, unix |
| `s` | `query` | `string` | Yes |  |

### `DELETE` `/link/{hash}`
**Summary**: Удаление ссылки  
**Operation ID**: `8a44bbd844aedfd1711c2612d7787408`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-location"></a>
## Tag: Location

### `GET` `/location.getCity`
**Operation ID**: `530db494baa8af934c776f2f77546096`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No | Строка поиска |
| `id` | `query` | `string` | No | Идентификатор города для получения его наименования |
| `country_id` | `query` | `string` | No | Идентификатор страны для сокращения списка |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `GET` `/location.getCountry`
**Operation ID**: `17c4e0ffd07818d8c26e28d63137e829`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No | Строка поиска |
| `id` | `query` | `string` | No | Идентификатор страны для получения его названия |

---

<a id="tag-login"></a>
## Tag: Login

### `DELETE` `/login`
**Summary**: Выход  
**Operation ID**: `a7940c7ecd4d941d00f7caf3258876f3`  

### `GET` `/login`
**Summary**: Проверка авторизации  
**Operation ID**: `323b87a1bde95b00d7c5e0714ed2b571`  

### `GET` `/login/accounts`
**Operation ID**: `c4dc1f75fe9932fb73b0e0a18bacc67a`  

### `GET` `/login/auth`
**Summary**: Список активных авторизаций  
**Operation ID**: `8ef6734460ceeaedbdb637ac39b7ecba`  

### `POST` `/login/auth/token`
**Summary**: Сгенерировать постоянный Token  
**Operation ID**: `9082b80ae48fd902ce9b2b28f97b430e`  

### `DELETE` `/login/auth/{hash}`
**Summary**: Отозвать авторизацию  
**Operation ID**: `a354677f360c347054ea6e9a20fde1d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/login/bridge`
**Summary**: Список связей  
**Operation ID**: `573b18f8214525ad849b586ac5e30289`  

### `DELETE` `/login/bridge/telegram/auth`
**Summary**: Удалить авторизацию  
**Operation ID**: `f4aecef53f52045dd14787416fb90b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `body (multipart/form-data)` | `string` | Yes |  |

### `POST` `/login/bridge/telegram/auth/2fa`
**Summary**: Отправить 2FA пароль  
**Operation ID**: `7e68d0494c6d52642e7563ba01f2365a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `password` | `body (multipart/form-data)` | `string` | Yes | Пароль |
| `bridge_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор связи |

### `POST` `/login/bridge/telegram/auth/qr`
**Summary**: Запросить авторизацию по QR  
**Operation ID**: `9469d664405b84272ecfd3c0d44e977a`  

### `GET` `/login/bridge/telegram/auth/qr/status`
**Summary**: Проверить авторизацию по QR  
**Operation ID**: `6d81e525ebd49399c4f0c1254e93f426`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `query` | `string` | Yes | Идентификатор связи |

### `POST` `/login/code`
**Summary**: 1. Запрос кода по почте  
**Operation ID**: `1a886bf73c5e38bdb59a0fc855846033`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `body (multipart/form-data)` | `string` | Yes | Почта |

### `PUT` `/login/code`
**Summary**: 2. Подтверждение кода  
**Operation ID**: `41ced760d0bca8553a50919871d88c2f`  

В ответ придет хэш код нужный для метода авторизации или регистрации(hash_code)          + список доступных профилей пользователя(profile)          + список компаний куда можно сделать инвайт(invite)         (Это настройка каким доменам почты можно сразу создавать себе учетную запись)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `body (multipart/form-data)` | `string` | Yes | Email. Формат: `local@domain.tld`, TLD 2–6 символов, допустимы кириллица в local/TLD и символы `- _ + .`. Максимум 255 символов. Приводится к нижнему регистру. |
| `code` | `body (multipart/form-data)` | `string` | Yes | Одноразовый код из письма: 6 цифр при стандартной генерации. Для части адресов код задаётся на стороне сервера и может быть другим, поэтому жёсткий `pattern` не указывается. Не более 255 символов. Пробелы по краям и HTML-теги снимаются. |
| `type` | `body (multipart/form-data)` | `string` | No | Фильтр учётных записей: `ARENA` — личные, `COMPANY` — корпоративные. Регистр не важен. Пустое или неизвестное значение трактуется как «без фильтра», ошибки нет. |

### `POST` `/login/company/{hash_code}`
**Summary**: 3. Создать новую компанию  
**Operation ID**: `45cb01252aaeea27d25f028f874fe554`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя.<br>В ON_PREMISE-сборке метод недоступен и сразу отдаёт LOGIN_0106.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | UUID из ответа `PUT /login/code` (поле `hash_code`); код должен быть подтверждён. |
| `domain` | `query` | `string` | Yes | Домен компании: только латиница `a-z`, цифры, `_` и `-`, без пробелов, регистр приводится к нижнему. Максимум 50 символов — всё, что длиннее, молча отбрасывается. Не должен совпадать с занятым или зарезервированным именем; недопустимые символы, резерв, занятость и пустота после очистки дают один и тот же LOGIN_0076. |
| `title` | `query` | `string` | No | Наименование компании. Необязательное: если пусто — берётся домен. До 255 символов; значение длиннее 255 символов приводит к ошибке сохранения (500). HTML-теги вырезаются. |
| `description` | `query` | `string` | No | Описание компании: до 1024 символов, последовательности пробелов схлопываются в один; всё, что длиннее, молча отбрасывается. |
| `lang` | `query` | `string` | Yes | Язык компании. Пустое или неизвестное значение молча заменяется значением по умолчанию. |

### `GET` `/login/company/{hash_code}/domain`
**Summary**: Проверка домена на доступность  
**Operation ID**: `3b0700e3f93bf3445534a2922fe61a6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |

### `GET` `/login/invite/company/list`
**Summary**: Список доступных приглашений в компанию по вашему email из профиля  
**Operation ID**: `32f8b7aa1bdbf45c2727a6b3d5c4ab8c`  

### `POST` `/login/invite/domain/{hash_code}/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда нет токена авторизации)  
**Operation ID**: `2866b111fe438703c7426154143aeb85`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода (метод Put /login/code) |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code) |

### `POST` `/login/invite/domain/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда есть токен авторизации)  
**Operation ID**: `03beaea584f69438eaaaa7d82a4fddca`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code или /invite/company/list) |

### `PUT` `/login/invite/{hash_code}/{hash}`
**Summary**: Создает код(ссылку) приглашения если из метода /login/invite/{hash} получен ответ set_user=false  
**Operation ID**: `02f5c49ccfd0eceb2ed968d54133f071`  

Перед использование вызовите метод получение hash_code по почте из раздела Login

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | UUID из ответа `PUT /login/code` (поле `hash_code`); код должен быть подтверждён. |
| `hash` | `path` | `string` | Yes | Хэш (код) из ссылки приглашения — поле `code`. Ограничений по формату со стороны API нет (в маршруте допускается произвольное значение): некорректный или уже использованный код даёт INVITE_0020. |

### `GET` `/login/invite/{hash}`
**Summary**: Информация по ссылке приглашения.  
**Operation ID**: `f338f8a1057d8c9bcc00e144b54ac01d`  

В ответ придет set_user: bool. Где true обозначает приватную ссылку на 1 пользователя(одноразовая, пользователь уже существует в системе),  а false публичную ссылку с ограничением на кол-во создаваемых пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |

### `PUT` `/login/invite/{hash}`
**Summary**: Создание учетной записи на основе приглашения ссылки приглашения. (set_user=true или есть user.hash)  
**Operation ID**: `6373faadfa11f6cd773e861cd5207e0a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `name` | `query` | `string` | No | Имя: до 500 символов; значение длиннее 500 символов приводит к ошибке сохранения (500). HTML-теги вырезаются, обрамляющие пробелы снимаются. |
| `surname` | `query` | `string` | No | Фамилия. Необязательная, по умолчанию пустая. До 500 символов; значение длиннее 500 символов приводит к ошибке сохранения (500). HTML-теги вырезаются, обрамляющие пробелы снимаются. |
| `nickname` | `query` | `string` | No | Никнейм. Обязателен для личных (не корпоративных) приглашений — пустое значение даёт INVITE_0003. До 255 символов; значение длиннее 255 символов приводит к ошибке сохранения (500). |
| `login` | `query` | `string` | No | Логин: только `a-z`, `0-9`, подчёркивание, минимум 4 символа. Регистр приводится к нижнему, часть после `@` отбрасывается, недопустимые символы заменяются на `_`, последовательности `_` схлопываются. Уникален в пределах компании, при пересечении добавляется суффикс `_1…_30`. До 1000 символов. INVITE_0024 означает и «занят», и «не удалось привести к допустимому виду». |
| `avatar_hash` | `query` | `string` | No | id аватара после заливки на сервер (UUID). Некорректный UUID молча игнорируется — аватар не устанавливается. |
| `birthday` | `query` | `string` | No | Дата рождения в формате `YYYY-MM-DD` (пример: 2022-06-16). Необязательная: некорректное или пустое значение трактуется как «не передано», дата в профиле обнуляется. |
| `city_id` | `query` | `string` | No | id города из справочника (UUID). Значение, не являющееся UUID, приводит к ошибке сохранения (500). |
| `lang` | `query` | `string` | Yes | Язык интерфейса. Пустое или неизвестное значение молча заменяется значением по умолчанию. |

### `POST` `/login/invite/{hash}/login`
**Summary**: Проверка доступность Login  
**Operation ID**: `098f97ca3d4b25004b527fd3b10c951b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code=) |
| `login` | `query` | `string` | No | Логин |

### `GET` `/login/list`
**Summary**: Список ваших профилей и приглашений в компании  
**Operation ID**: `426a4b320e3dd64e7bc24bb060932845`  

### `GET` `/login/public/link`
**Summary**: Получение публичных данных по hash  
**Operation ID**: `67cf746d60f4c0ae34932026bacb6ca6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_name` | `query` | `string` | No | Example: lenza |
| `user_name` | `query` | `string` | No | Example: login@lenza \|\| login |
| `user_hash` | `query` | `string` | No | Example: 18830251-4ecb-4ddf-b1a1-18c220f2301a |
| `arena_hash` | `query` | `string` | No | Example: 6e3cfb0c-58d4-4646-95ee-a6bb6f32a09c |
| `chat_hash` | `query` | `string` | No | Example: 0660ed82-cc69-41b0-b662-aa7e2800de28 |
| `invite_hash` | `query` | `string` | No | Example: QShcrT2vPt \|\| 45a8438af717083ff5b05993bef64ab9c5496694 |

### `POST` `/login/refresh`
**Summary**: Обновление токена авторизации (Старый будет удален из базы)  
**Operation ID**: `994db0f12ee4ca37d501f1a4bfc087f2`  

Обязательно в заголовке передавать старый токен(который в куках).\nКогда будет refresh, то его тоже нужно будет передавать.\nCookie media ставится всем. Поля media и media_expires_at в JSON — только мобильному клиенту (UA allowlist и http://localhost:8317-8319). Веб и Electron их не получают.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `time` | `query` | `integer` | No | + кол-во секунд к времени жизни |

### `POST` `/login/socket/token`
**Operation ID**: `2f1cb3aad4868b6210e32b3228b2c40e`  

### `POST` `/login/user/{hash_code}`
**Summary**: Создание учетной записи  
**Operation ID**: `3ef5efd4b773d54649e6789254e10851`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `lang` | `query` | `string` | Yes | Язык |

### `POST` `/login/{hash_code}/auth`
**Summary**: 3. Вход под выбранным пользователем  
**Operation ID**: `c203fa27e58be8337b511b1073b79dae`  

Позволяет выполнить вход под выбранным пользователем, возвращает токен авторизации + доп поля.          Либо возвращает ошибку ваша учетная запись ожидает выполнение метода приглашения, тогда нужно выполнить методы из раздела Invite

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода |
| `user_hash` | `query` | `string` | Yes | Хэш пользователя |
| `time` | `query` | `integer` | No | + кол-во секунд к времени жизни |

### `GET` `/login/{hash_code}/domain` *(DEPRECATED)*
**Summary**: Проверка домена на доступность (Move to GET /login/company/{hash_code}/domain)  
**Operation ID**: `34190e53fd148fea910327692554ec0e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |

---

<a id="tag-login-auth"></a>
## Tag: Login_Auth

### `GET` `/login/auth`
**Summary**: Список активных авторизаций  
**Operation ID**: `8ef6734460ceeaedbdb637ac39b7ecba`  

### `POST` `/login/auth/token`
**Summary**: Сгенерировать постоянный Token  
**Operation ID**: `9082b80ae48fd902ce9b2b28f97b430e`  

### `DELETE` `/login/auth/{hash}`
**Summary**: Отозвать авторизацию  
**Operation ID**: `a354677f360c347054ea6e9a20fde1d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-login-bridge"></a>
## Tag: Login_Bridge

### `GET` `/login/bridge`
**Summary**: Список связей  
**Operation ID**: `573b18f8214525ad849b586ac5e30289`  

### `DELETE` `/login/bridge/telegram/auth`
**Summary**: Удалить авторизацию  
**Operation ID**: `f4aecef53f52045dd14787416fb90b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `body (multipart/form-data)` | `string` | Yes |  |

### `POST` `/login/bridge/telegram/auth/2fa`
**Summary**: Отправить 2FA пароль  
**Operation ID**: `7e68d0494c6d52642e7563ba01f2365a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `password` | `body (multipart/form-data)` | `string` | Yes | Пароль |
| `bridge_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор связи |

### `POST` `/login/bridge/telegram/auth/qr`
**Summary**: Запросить авторизацию по QR  
**Operation ID**: `9469d664405b84272ecfd3c0d44e977a`  

### `GET` `/login/bridge/telegram/auth/qr/status`
**Summary**: Проверить авторизацию по QR  
**Operation ID**: `6d81e525ebd49399c4f0c1254e93f426`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `query` | `string` | Yes | Идентификатор связи |

---

<a id="tag-login-code"></a>
## Tag: Login_Code

### `POST` `/login/code`
**Summary**: 1. Запрос кода по почте  
**Operation ID**: `1a886bf73c5e38bdb59a0fc855846033`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `body (multipart/form-data)` | `string` | Yes | Почта |

### `PUT` `/login/code`
**Summary**: 2. Подтверждение кода  
**Operation ID**: `41ced760d0bca8553a50919871d88c2f`  

В ответ придет хэш код нужный для метода авторизации или регистрации(hash_code)          + список доступных профилей пользователя(profile)          + список компаний куда можно сделать инвайт(invite)         (Это настройка каким доменам почты можно сразу создавать себе учетную запись)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `body (multipart/form-data)` | `string` | Yes | Email. Формат: `local@domain.tld`, TLD 2–6 символов, допустимы кириллица в local/TLD и символы `- _ + .`. Максимум 255 символов. Приводится к нижнему регистру. |
| `code` | `body (multipart/form-data)` | `string` | Yes | Одноразовый код из письма: 6 цифр при стандартной генерации. Для части адресов код задаётся на стороне сервера и может быть другим, поэтому жёсткий `pattern` не указывается. Не более 255 символов. Пробелы по краям и HTML-теги снимаются. |
| `type` | `body (multipart/form-data)` | `string` | No | Фильтр учётных записей: `ARENA` — личные, `COMPANY` — корпоративные. Регистр не важен. Пустое или неизвестное значение трактуется как «без фильтра», ошибки нет. |

---

<a id="tag-login-company"></a>
## Tag: Login_Company

### `POST` `/login/company/{hash_code}`
**Summary**: 3. Создать новую компанию  
**Operation ID**: `45cb01252aaeea27d25f028f874fe554`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя.<br>В ON_PREMISE-сборке метод недоступен и сразу отдаёт LOGIN_0106.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | UUID из ответа `PUT /login/code` (поле `hash_code`); код должен быть подтверждён. |
| `domain` | `query` | `string` | Yes | Домен компании: только латиница `a-z`, цифры, `_` и `-`, без пробелов, регистр приводится к нижнему. Максимум 50 символов — всё, что длиннее, молча отбрасывается. Не должен совпадать с занятым или зарезервированным именем; недопустимые символы, резерв, занятость и пустота после очистки дают один и тот же LOGIN_0076. |
| `title` | `query` | `string` | No | Наименование компании. Необязательное: если пусто — берётся домен. До 255 символов; значение длиннее 255 символов приводит к ошибке сохранения (500). HTML-теги вырезаются. |
| `description` | `query` | `string` | No | Описание компании: до 1024 символов, последовательности пробелов схлопываются в один; всё, что длиннее, молча отбрасывается. |
| `lang` | `query` | `string` | Yes | Язык компании. Пустое или неизвестное значение молча заменяется значением по умолчанию. |

### `GET` `/login/company/{hash_code}/domain`
**Summary**: Проверка домена на доступность  
**Operation ID**: `3b0700e3f93bf3445534a2922fe61a6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |

### `GET` `/login/{hash_code}/domain` *(DEPRECATED)*
**Summary**: Проверка домена на доступность (Move to GET /login/company/{hash_code}/domain)  
**Operation ID**: `34190e53fd148fea910327692554ec0e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |

---

<a id="tag-login-invite"></a>
## Tag: Login_Invite

### `GET` `/login/invite/company/list`
**Summary**: Список доступных приглашений в компанию по вашему email из профиля  
**Operation ID**: `32f8b7aa1bdbf45c2727a6b3d5c4ab8c`  

### `POST` `/login/invite/domain/{hash_code}/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда нет токена авторизации)  
**Operation ID**: `2866b111fe438703c7426154143aeb85`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода (метод Put /login/code) |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code) |

### `POST` `/login/invite/domain/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда есть токен авторизации)  
**Operation ID**: `03beaea584f69438eaaaa7d82a4fddca`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code или /invite/company/list) |

### `PUT` `/login/invite/{hash_code}/{hash}`
**Summary**: Создает код(ссылку) приглашения если из метода /login/invite/{hash} получен ответ set_user=false  
**Operation ID**: `02f5c49ccfd0eceb2ed968d54133f071`  

Перед использование вызовите метод получение hash_code по почте из раздела Login

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | UUID из ответа `PUT /login/code` (поле `hash_code`); код должен быть подтверждён. |
| `hash` | `path` | `string` | Yes | Хэш (код) из ссылки приглашения — поле `code`. Ограничений по формату со стороны API нет (в маршруте допускается произвольное значение): некорректный или уже использованный код даёт INVITE_0020. |

### `GET` `/login/invite/{hash}`
**Summary**: Информация по ссылке приглашения.  
**Operation ID**: `f338f8a1057d8c9bcc00e144b54ac01d`  

В ответ придет set_user: bool. Где true обозначает приватную ссылку на 1 пользователя(одноразовая, пользователь уже существует в системе),  а false публичную ссылку с ограничением на кол-во создаваемых пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |

### `PUT` `/login/invite/{hash}`
**Summary**: Создание учетной записи на основе приглашения ссылки приглашения. (set_user=true или есть user.hash)  
**Operation ID**: `6373faadfa11f6cd773e861cd5207e0a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `name` | `query` | `string` | No | Имя: до 500 символов; значение длиннее 500 символов приводит к ошибке сохранения (500). HTML-теги вырезаются, обрамляющие пробелы снимаются. |
| `surname` | `query` | `string` | No | Фамилия. Необязательная, по умолчанию пустая. До 500 символов; значение длиннее 500 символов приводит к ошибке сохранения (500). HTML-теги вырезаются, обрамляющие пробелы снимаются. |
| `nickname` | `query` | `string` | No | Никнейм. Обязателен для личных (не корпоративных) приглашений — пустое значение даёт INVITE_0003. До 255 символов; значение длиннее 255 символов приводит к ошибке сохранения (500). |
| `login` | `query` | `string` | No | Логин: только `a-z`, `0-9`, подчёркивание, минимум 4 символа. Регистр приводится к нижнему, часть после `@` отбрасывается, недопустимые символы заменяются на `_`, последовательности `_` схлопываются. Уникален в пределах компании, при пересечении добавляется суффикс `_1…_30`. До 1000 символов. INVITE_0024 означает и «занят», и «не удалось привести к допустимому виду». |
| `avatar_hash` | `query` | `string` | No | id аватара после заливки на сервер (UUID). Некорректный UUID молча игнорируется — аватар не устанавливается. |
| `birthday` | `query` | `string` | No | Дата рождения в формате `YYYY-MM-DD` (пример: 2022-06-16). Необязательная: некорректное или пустое значение трактуется как «не передано», дата в профиле обнуляется. |
| `city_id` | `query` | `string` | No | id города из справочника (UUID). Значение, не являющееся UUID, приводит к ошибке сохранения (500). |
| `lang` | `query` | `string` | Yes | Язык интерфейса. Пустое или неизвестное значение молча заменяется значением по умолчанию. |

### `POST` `/login/invite/{hash}/login`
**Summary**: Проверка доступность Login  
**Operation ID**: `098f97ca3d4b25004b527fd3b10c951b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code=) |
| `login` | `query` | `string` | No | Логин |

---

<a id="tag-login-user"></a>
## Tag: Login_User

### `POST` `/login/user/{hash_code}`
**Summary**: Создание учетной записи  
**Operation ID**: `3ef5efd4b773d54649e6789254e10851`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `lang` | `query` | `string` | Yes | Язык |

---

<a id="tag-message"></a>
## Tag: Message

### `GET` `/chat/{hash}/tag/message`
**Summary**: Список сообщений по нескольким тегам (сортировка по дате)  
**Operation ID**: `f773536eca28b02beb6cf0aca8bc4135`  

Лента сообщений канала, помеченных любым (mode=any) или всеми (mode=all) выбранными тегами; публикация с несколькими выбранными тегами возвращается один раз. tags[] — теги этого канала: чужой или удалённый тег — 400 «tag not found» (CHAT_0254), пустой список — 400 (CHAT_0255), больше 20 — 400 (CHAT_0256). Курсор общий для всей выборки: date (UTC секунды) последней полученной публикации и hash_message — её hash; без hash_message курсор только по date, и публикации с одинаковым create_date могут теряться или повторяться на границе страниц. hash_message без date игнорируется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `tags[]` | `query` | Array of `string` | Yes | Идентификаторы тегов канала (1..20) |
| `mode` | `query` | `string` | No | any — с любым из тегов, all — со всеми тегами |
| `limit` | `query` | `integer` | No | Кол-во сообщений (макс 30) |
| `sort` | `query` | `string` | No | Сортировка по дате |
| `date` | `query` | `integer` | No | Метка UTC секунды (курсор). Опционально |
| `hash_message` | `query` | `string` | No | Hash последней полученной публикации (tie-breaker курсора, используется вместе с date). Опционально |

### `GET` `/chat/{hash}/tag/{hash_tag}/message`
**Summary**: Список сообщений по тегу (сортировка по дате)  
**Operation ID**: `cd8b6a35a9333ef04646929598e043a2`  

Возвращает сообщения канала, помеченные данным тегом, отсортированные по дате создания.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |
| `limit` | `query` | `integer` | No | Кол-во сообщений (макс 30) |
| `sort` | `query` | `string` | No | Сортировка по дате |
| `date` | `query` | `integer` | No | Метка UTC секунды (курсор). Опционально |

### `GET` `/message`
**Summary**: Список сообщений по чату  
**Operation ID**: `799790559f1e828b1fac2d5d38af06a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Идентификатор чата |
| `limit` | `query` | `integer` | No | Кол-во сообщений |
| `sort` | `query` | `string` | No | Sorting |
| `date` | `query` | `integer` | Yes | Метка UTC секунды |
| `only_update` | `query` | `boolean` | No | Сделать выборку по дате обновления |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `system_messages` | `query` | `boolean` | No |  |

### `POST` `/message`
**Summary**: Создать сообщение  
**Operation ID**: `e8c216ac24c5d47ea1a844707c95df1f`  

Ответ: hash, created_at_ms, masked. Если сообщение отправлено с тегами (tags[] и/или tag_names[]), в ответ добавляется поле tags — массив объектов тега (Chat-Tag), тот же вид, что в GET /message/{hash}. Без тегов ключ не отдаётся.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `body (multipart/form-data)` | `string` | No | UUID сообщения: создать сообщение с этим идентификатором вместо серверного. Обычно не передаётся. Некорректный UUID трактуется как «не передано» и молча игнорируется. |
| `tmp_key` | `body (multipart/form-data)` | `string` | No | Временный ключ клиента (не идентификатор): по нему клиент сопоставляет ответ с отправленным сообщением. Не более 255 символов. |
| `message_tmp_key` | `body (multipart/form-data)` | `string` | No | Временный ключ создаваемого сообщения при дублировании в чат через `send_to_chat` (не идентификатор). Ограничений по длине нет. |
| `content` | `body (multipart/form-data)` | `string` | No | Текст сообщения либо JSON (`{"title": ..., "text": ..., "entities": [...]}`). Для приглашения персональным упоминанием в треде укажите `threadInvite` в entity упоминания со значением UUID треда или его корневого сообщения. Не более 119 999 символов; лимит считается в байтах, поэтому для UTF-8 фактический предел в 2–4 раза меньше. Всё, что длиннее, молча отбрасывается без ошибки. Для `title` внутри JSON — не более 1999 символов, снятие лишнего работает так же. Пустой текст допустим только при наличии вложений, ссылки или голосового сообщения, иначе `MESSAGE_0084`. |
| `preserve_draft` | `body (multipart/form-data)` | `boolean` | No | Сохранить текущий черновик чата после отправки сообщения. |
| `links[]` | `body (multipart/form-data)` | Array of `string` | No | UUID ссылок (ссылки, созданные заранее через отдельный метод). Невалидные UUID молча отбрасываются. |
| `subject_hash` | `body (multipart/form-data)` | `string` | No | UUID чата. Допустим и UUID сообщения: тогда тред этого сообщения находится или создаётся автоматически. Пустой — ошибка. Некорректный UUID трактуется как «не передано» и молча игнорируется. |
| `send_to_chat` | `body (multipart/form-data)` | `boolean` | No | Продублировать сообщение в чат. Работает только если чат создан на основе сообщения (тред), иначе значение молча сбрасывается. |
| `send_to_chat_hash` | `body (multipart/form-data)` | `string` | No | UUID чата-получателя для `send_to_chat` (не идентификатор сообщения). |
| `voice_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор файла голосового сообщения (числовой, устаревший вариант `voice`). |
| `voice` | `body (multipart/form-data)` | `string` | No | UUID файла голосового сообщения: сообщение получает тип `VOICE`, файл берётся как вложение. |
| `clip` | `body (multipart/form-data)` | `string` | No | [LEN-4837] UUID видеофайла кружка: сообщение получает тип `CLIP`, файл берётся единственным вложением (`attachments` при этом игнорируется). Старый бэк параметр не знает, поэтому клиент шлёт тот же UUID и в `attachments` — там кружок приходит обычным видео. |
| `poll` | `body (multipart/form-data)` | `string` | No | JSON опроса: сообщение получает тип `POLL`. Поля: `question` (обязательно, до 255), `description` (до 1024), `options` (обязательно, 2–12 строк до 100 символов), `type` (`regular`\|`quiz`), `is_anonymous` (по умолчанию true), `allow_multiple`, `allow_add_options`, `allow_revote`, `shuffle_options` (по умолчанию true), `hide_results_until_close` (учитывается только с `close_date`), `close_date` (unix или ISO 8601, в будущем), для `quiz` — `correct_option_ids` (индексы в `options`) и `explanation` (до 200). При пустом `content` текстом сообщения становится вопрос. |
| `waveform` | `body (multipart/form-data)` | `string` | No | Огибающая голосового сообщения — JSON-массив целых: `[12,54,67]`. Тот же массив принимается и в виде списка полей `waveform[]=12&waveform[]=54`. Игнорируется, если не передан `voice`/`voice_id`. |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов. Невалидные UUID молча отбрасываются. |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, превью которых скрыть спойлером до нажатия (в ответе и сокет-событии у такого файла появляется `has_media_spoiler: true`). Применяется только к фото и видео, кроме отправленных как документ (`as_document`); прочие UUID молча игнорируются. Список привязан к идентификаторам, а не к позициям: порядок `attachments` на него не влияет. |
| `tags` | `body (multipart/form-data)` | Array of `string` | No | Идентификаторы тегов канала. Теги чужого сервера или недоступные отклоняются с ошибкой; при обязательных тегах в чате пустой список — ошибка. |
| `tag_names` | `body (multipart/form-data)` | Array of `string` | No | Имена тегов без «#». Тег ищется в чате без учёта регистра, при отсутствии создаётся (личка/беседа — любым участником, канал/группа — только владельцем и администраторами). Недопустимые имена молча пропускаются. Работает вместе с tags[]. |
| `bridge_id` | `body (multipart/form-data)` | `string` | No | UUID внешнего моста (bridge): сообщение отправляется от имени связанного внешнего пользователя, а не текущего. |
| `priority` | `body (multipart/form-data)` | `string` | No | Приоритет сообщения: `normal` (по умолчанию), `low` — без звука (доставка и пуш без звука, счётчик непрочитанных и статус чата как обычно), `critical` — пробивает тишину (DND). `critical` обычным пользователям недоступен: запрос отклоняется. Регистр не важен, неизвестное значение молча приводится к `normal`. |

### `GET` `/message/alpha/unread`
**Summary**: Список message_id которые ожидают прочитки  
**Operation ID**: `afffc3e2dc5a9946c23b4c2a1c284d9c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No |  |

### `POST` `/message/attachment/{attachment_hash}/forward/{subject_hash}`
**Summary**: Переслать файл из сообщения в другой чат  
**Operation ID**: `fee9d318124115ac2640290203b5a50a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `attachment_hash` | `path` | `string` | Yes | Идентификатор файла который переслать |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата куда переслать |
| `hash` | `body (multipart/form-data)` | `string` | No | Идентификатор нового сообщения |

### `GET` `/message/chat/{hash}/pin`
**Operation ID**: `245a5dc69816b0accf592e9f2a8c1b75`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |

### `GET` `/message/count/from_to`
**Operation ID**: `c7931a9df9f6e2308513d712fcfec39c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Идентификатор чата |
| `from` | `query` | `integer` | Yes |  |
| `to` | `query` | `integer` | Yes |  |

### `GET` `/message/list`
**Summary**: Список сообщений  
**Operation ID**: `9ca475a1547e0a5fd61941585a222cc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No |  |
| `limit` | `query` | `integer` | No | Кол-во сообщений |
| `offset` | `query` | `integer` | No | Отступ выборки (работает совместно с limit) |
| `sort` | `query` | `string` | No | Sorting |
| `date` | `query` | `integer` | No | Метка UTC секунды (по умолчанию — текущее время) |
| `only_unread` | `query` | `boolean` | No |  |
| `system_messages` | `query` | `boolean` | No |  |

### `GET` `/message/read`
**Summary**: Получаем информацию о прочтении  
**Operation ID**: `04874a5bd00865df10d1aefc70bf9408`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | Yes |  |

### `POST` `/message/read`
**Summary**: Прочитать чат/сообщения  
**Operation ID**: `8dbbf7e3ae6e46b1bb38d7c5287cf503`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No | Идентификатор чата (Прочитает весь чат) |
| `message_hash` | `query` | `string` | No | Прочитать сообщения и все до него |
| `arena_id` | `query` | `string` | No | Прочитать все сообщения по arena_id |
| `bridge_id` | `query` | `string` | No |  |
| `counters` | `query` | `boolean` | No | Вернуть счётчики чата после прочтения вместо true (не действует для arena_id и bridge_id). counters — по hash чата, поля как в /chat/counters: count_unread, count_unread_alpha, count_unread_thread, is_unread, last_read_at_ms. Для треда там же родительский чат (parent_subject_hash) — прочтение треда меняет его count_unread_thread. subject_hash — чат, к которому отнесено прочтение (для ответа треда — сам тред); null, если точку прочтения не нашли |

### `PUT` `/message/read/reactions`
**Summary**: Прочитать все реакции у сообщений  
**Operation ID**: `516dcca73dbdc0d0ea70fe3ca912c628`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | Yes |  |

### `POST` `/message/received`
**Summary**: Получить сообщение  
**Operation ID**: `33f4b5adbbb78f09caa7ea5caba5f0a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Hash полученных сообщений — один или пачкой: hash=a,b,c, hash[]=a&hash[]=b или JSON-массив. Не больше 500 хэшей за запрос (значение по умолчанию, может быть изменено на сервере) |
| `bridge_id` | `query` | `string` | No | Подтвердить от внешнего профиля (bridge) |

### `GET` `/message/scheduled`
**Operation ID**: `9fe7dd3b2326d22824cba0c5e4588f26`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `POST` `/message/scheduled`
**Operation ID**: `28fb788459edd9aed707a27a92d32a9e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `body (multipart/form-data)` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No |  |
| `send_at` | `body (multipart/form-data)` | `integer` | No | Обязательно при send_type = TIME |
| `send_type` | `body (multipart/form-data)` | `string` | No | Триггер отправки: TIME — по времени, ONLINE — когда собеседник в сети или закончилась пауза уведомлений (только приватный чат) |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, скрыть спойлером до нажатия (только фото и видео, кроме отправленных как документ (`as_document`); прочие UUID молча игнорируются). Флаг доезжает до сообщения при публикации из очереди. |
| `draft` | `body (multipart/form-data)` | `boolean` | No | Создать из драфта |

### `DELETE` `/message/scheduled/{hash}`
**Operation ID**: `23af37377d69de0c6cbd1623438e2c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/message/scheduled/{hash}`
**Operation ID**: `e0fb0a54da9611dd526c8a5ddcc95364`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No | Новый текст. Если не передан — текст остаётся прежним |
| `send_at` | `body (multipart/form-data)` | `integer` | No | Если не передан — время остаётся прежним. Обязательно, если итоговый send_type = TIME и время не сохранено в записи; для ONLINE не передавать, чтобы сохранить ожидание триггера |
| `send_type` | `body (multipart/form-data)` | `string` | No | Изменить триггер отправки: TIME — по времени, ONLINE — когда собеседник в сети или закончилась пауза уведомлений (только приватный чат) |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов. Если не передан — вложения остаются прежние; пустой массив — удалить все вложения |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, скрыть спойлером до нажатия (только фото и видео, кроме `as_document`). Задаёт флаги явно для всех вложений нового списка; без параметра флаги не меняются. |

### `POST` `/message/scheduled/{hash}/send`
**Operation ID**: `70a3b691922c81dcaf586477ae4d555d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/message/unread`
**Summary**: Список непрочитанных  
**Operation ID**: `ffe884ccfff8ce88eb61ca30ab22c780`  

Все чаты + тредсы где есть новые сообщения. В каждом чате/тредсе первое новое сообщение + 20 до него и 20 после него

### `GET` `/message/{hash}`
**Operation ID**: `222ff7da93cdf32d540cb9d4485756a4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `PATCH` `/message/{hash}`
**Summary**: Изменить сообщение  
**Operation ID**: `a65ce5af5b591b8ff340b65684be723c`  

Редактирование сообщения: текст, вложения, теги. Текст правит только автор; теги — владелец канала, администраторы и автор.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `content` | `body (multipart/form-data)` | `string` | No |  |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No |  |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, скрыть спойлером до нажатия (только фото и видео, кроме отправленных как документ (`as_document`); прочие UUID молча игнорируются). Список задаёт флаги явно для всех вложений нового списка — так спойлер можно и поставить, и снять с уже прикреплённого файла. Без параметра флаги существующих вложений не меняются. |
| `tags` | `body (multipart/form-data)` | Array of `string` | No | Полный список id тегов (замена); без значений — снять все теги. Без параметра — теги не трогаются. |
| `tag_names` | `body (multipart/form-data)` | Array of `string` | No | Имена тегов без «#»: дополняют tags[], итоговый список заменяет теги сообщения. Тег ищется в канале без учёта регистра, при отсутствии создаётся (личка/беседа — любым участником, канал/группа — только владельцем и администраторами). Недопустимые имена молча пропускаются. |

### `PUT` `/message/{hash}` *(DEPRECATED)*
**Summary**: Изменить сообщение  
**Operation ID**: `de56f12189c372dba785524521b5def1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `content` | `body (multipart/form-data)` | `string` | Yes |  |

### `DELETE` `/message/{hash}/cancel`
**Summary**: Отменить отправленное сообщение: создатель — в пределах 12 часов, админ и овнер чата — в пределах 72 часов. Свои сообщения в чатах Арены и в личных переписках пользователей Арены удаляются без срока давности  
**Operation ID**: `d9cfab2d271c71b3e86a060f41609ac6`  

Событие message-cancel в канал chat. Если отменяется ответ треда — вдогонку message-update по КОРНЮ треда (is_thread_reply=true): у него изменились count_reply/last_reply_at, и плашку «N ответов» надо перерисовать. Симметрично созданию ответа. [LEN-2608] В ТЕМАТИЧЕСКОМ чате (forum_public/forum_private) публикация удаляется вместе со своим тредом: ответы гасятся, чат-тред удаляется (подписчикам треда уходит chat-deleted по его хэшу), а сама публикация приходит обычным message-cancel, а НЕ message-update со стабом «удалено». В остальных типах чатов поведение прежнее: сообщение с живым тредом остаётся в ленте как «удалено». [LEN-4176] Удаление сообщения ИИ-заметок (MEETING_NOTES) удаляет и сами заметки: резюме и транскрипт стираются, идущая запись заметок останавливается, из раздела «Звонки» → «ИИ-заметки» они пропадают. Восстановить их нельзя.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `GET` `/message/{hash}/current`
**Summary**: Предыдущие 15 + Выбранное + Следующие 15 сообщений  
**Operation ID**: `e8f2dc30be825250e0d72956ddce4a47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Кол-во сообщений до и после (Min 1, Max 30) |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `deleted` | `query` | `boolean` | No | Отдавать удалённые сообщения тумбстоунами (is_cancel=true, type=DELETED, без контента) — чтобы в num не было дыр. По умолчанию удалённые без живого треда пропускаются |

### `GET` `/message/{hash}/history`
**Operation ID**: `5fcff75aae5ed09a1ac3e9d81c7cf3af`  

История изменений

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{hash}/link`
**Summary**: Добавление ссылок в сообщение  
**Operation ID**: `5e62c7b8d5f94f9d4a984be387ae8987`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `integer` | Yes | Идентификатор сообщения |
| `links` | `query` | Array of `string` | Yes | Список линков (uuid) |

### `PUT` `/message/{hash}/listened`
**Summary**: Отметка сообщения как прослушанное  
**Operation ID**: `87458dc8ee1a0e04d503de3ac57b9adc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `GET` `/message/{hash}/next`
**Summary**: Следующие n сообщений  
**Operation ID**: `df4f4ede00c8c885b35c3bef2680f5ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Max 100 |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `deleted` | `query` | `boolean` | No | Отдавать удалённые сообщения тумбстоунами (is_cancel=true, type=DELETED, без контента) — чтобы в num не было дыр. По умолчанию удалённые без живого треда пропускаются |

### `DELETE` `/message/{hash}/pin`
**Operation ID**: `96b4b7f2de2da9c8dfcaa9661c429583`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{hash}/pin`
**Operation ID**: `d2e36f71ed3a10f54c7280cd4795a8eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `GET` `/message/{hash}/poll`
**Summary**: Получить опрос сообщения  
**Operation ID**: `7f1a3f1c49f7cae8c9f6ae7495cb044f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `compact_voters` | `query` | `boolean` | No | Возвращать до трёх голосовавших на вариант |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `PATCH` `/message/{hash}/poll`
**Summary**: Редактировать опрос до голосования или добавить варианты  
**Operation ID**: `c4bad8f5e2907a3f0cd9735bf8788b77`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `compact_voters` | `query` | `boolean` | No | Возвращать до трёх голосовавших на вариант |
| `hash` | `path` | `string` | Yes |  |
| `poll` | `body (application/json)` | `string` | No | JSON опроса, как в POST /message |
| `append_text` | `body (application/json)` | `string` | No | Один новый вариант к существующему опросу |

### `POST` `/message/{hash}/poll/close`
**Summary**: Закрыть опрос  
**Operation ID**: `c4e5de804315cdb743a7d61b1150f33c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `compact_voters` | `query` | `boolean` | No | Возвращать до трёх голосовавших на вариант |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{hash}/poll/delete`
**Summary**: Удалить опрос  
**Operation ID**: `3bc8a8327739e0b265f4fd5ab7b43aaa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{hash}/poll/option`
**Summary**: Добавить вариант в опрос  
**Operation ID**: `c9e0a3b3c5894389eb7a3895b4273e1e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `compact_voters` | `query` | `boolean` | No | Возвращать до трёх голосовавших на вариант |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `text` | `body (multipart/form-data)` | `string` | Yes | Текст варианта |

### `GET` `/message/{hash}/poll/options/{option_id}/voters`
**Summary**: Получить страницу голосовавших за вариант открытого опроса  
**Operation ID**: `97dd928fecb851f335fc0db27465c871`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `option_id` | `path` | `string` | Yes |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |

### `POST` `/message/{hash}/poll/vote`
**Summary**: Проголосовать в опросе  
**Operation ID**: `ba4280cba90fbb8b637a2da80eb4f503`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `compact_voters` | `query` | `boolean` | No | Возвращать до трёх голосовавших на вариант |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `option_ids` | `body (multipart/form-data)` | Array of `string` | No | Идентификаторы вариантов; пустой список снимает голос (только при allow_revote) |

### `GET` `/message/{hash}/prev`
**Summary**: Предыдущие n сообщений  
**Operation ID**: `2437798bdbbb7c4a221f87ac97f0fc9d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Max 100 |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `deleted` | `query` | `boolean` | No | Отдавать удалённые сообщения тумбстоунами (is_cancel=true, type=DELETED, без контента) — чтобы в num не было дыр. По умолчанию удалённые без живого треда пропускаются |

### `DELETE` `/message/{hash}/reaction`
**Summary**: Удалить реакцию  
**Operation ID**: `e963f1be14262cb7c6c8000410c29886`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `name` | `query` | `string` | Yes | Наименование эмодзи (нижний регистр/пробелы заменяем на _) https://unicode.org/emoji/charts/full-emoji-list.html |

### `GET` `/message/{hash}/reaction`
**Summary**: Получить реакции  
**Operation ID**: `7035c1aa4ca9134d9c1f7cdf5c4e6469`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `name` | `query` | `string` | Yes |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No |  |

### `PUT` `/message/{hash}/read/mention`
**Summary**: Прочитать меншен у сообщения  
**Operation ID**: `d82ee1c4f6cb4e60c23a0a28ee3fa4d2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `PUT` `/message/{hash}/read/reactions`
**Summary**: Прочитать все реакции у сообщения  
**Operation ID**: `5c2f1e0a39b826296bcca9b0cf059728`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{hash}/report`
**Summary**: Репорт на сообщение  
**Operation ID**: `0ee282ddcbfb0115ab1d1698f66c80bd`  

Жалоба на сообщение: текст жалобы (кто пожаловался, автор сообщения, текст, чат, причина и пояснение) передаётся в техподдержку. Возвращает `true`. Принимается только от того, кто видит само сообщение, — иначе по чужому UUID содержимое закрытой переписки ушло бы в поддержку по чужой жалобе.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID сообщения, на которое жалуются. Сообщение должно существовать и быть доступно этому пользователю, иначе `MESSAGE_0150`. |
| `reason` | `query` | `string` | Yes | Причина жалобы — непустая строка. Ограничений по формату нет: значение только подставляется в текст обращения. |
| `comment` | `query` | `string` | Yes | Пояснение к жалобе — непустая строка. Ограничений по формату нет: значение только подставляется в текст обращения. |

### `GET` `/message/{hash}/who_read`
**Summary**: Информация о тех кто прочитал сообщение  
**Operation ID**: `f2ceba5e6082024f2f99b0fc487242f2`  

#read

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |

### `POST` `/message/{message_hash}/forward/{subject_hash}`
**Summary**: Переслать сообщение в другой чат  
**Operation ID**: `8be0e93743e0e7387bb94036256e42fc`  

Пересылаются обычные (MESSAGE) и голосовые (VOICE) сообщения, остальные типы — MESSAGE_0045.<br> [LEN-4176] Готовые ИИ-заметки (MEETING_NOTES с param.status = ready) пересылаются сообщением того же типа с тем же param (Message-View-MeetingNotes): получатель видит карточку заметок, а текст резюме догружает отдельно по своему доступу. Заметки в других статусах и сообщение о записи звонка (MEETING_RECORD) не пересылаются. «Переслать» из панели заметок — этот же метод с message_id из GET /api/voice/notes/{session_id} (получателю пересылки там приходит hash его копии), а не отправка файла .md в чат.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `message_hash` | `path` | `string` | Yes | Идентификатор сообщения который переслать |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата куда переслать |
| `hash` | `body (multipart/form-data)` | `string` | No | Идентификатор нового сообщения |

### `GET` `/message/{subject_hash}/list`
**Summary**: Список сообщений по чату  
**Operation ID**: `2b90153da3a1b1d1ae7285c1bc0ebbdb`  

По умолчанию возвращает первое непрочитанное сообщение 30 до и 30 после сообщений. Либо просто возвращает 30 последних сообщений.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `deleted` | `query` | `boolean` | No | Отдавать удалённые сообщения тумбстоунами (is_cancel=true, type=DELETED, без контента) — чтобы в num не было дыр. По умолчанию удалённые без живого треда пропускаются |

### `GET` `/messages`
**Summary**: Полные сообщения по списку hash с проверкой прав  
**Operation ID**: `725705e913ad3f87ef90eb2a0eb9c4a8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | `string` | Yes | Список hash сообщений через запятую (порядок сохраняется) |

---

<a id="tag-message-scheduled"></a>
## Tag: Message_Scheduled

### `GET` `/message/scheduled`
**Operation ID**: `9fe7dd3b2326d22824cba0c5e4588f26`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |

### `POST` `/message/scheduled`
**Operation ID**: `28fb788459edd9aed707a27a92d32a9e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `body (multipart/form-data)` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No |  |
| `send_at` | `body (multipart/form-data)` | `integer` | No | Обязательно при send_type = TIME |
| `send_type` | `body (multipart/form-data)` | `string` | No | Триггер отправки: TIME — по времени, ONLINE — когда собеседник в сети или закончилась пауза уведомлений (только приватный чат) |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, скрыть спойлером до нажатия (только фото и видео, кроме отправленных как документ (`as_document`); прочие UUID молча игнорируются). Флаг доезжает до сообщения при публикации из очереди. |
| `draft` | `body (multipart/form-data)` | `boolean` | No | Создать из драфта |

### `DELETE` `/message/scheduled/{hash}`
**Operation ID**: `23af37377d69de0c6cbd1623438e2c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/message/scheduled/{hash}`
**Operation ID**: `e0fb0a54da9611dd526c8a5ddcc95364`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `body (multipart/form-data)` | `string` | No | Новый текст. Если не передан — текст остаётся прежним |
| `send_at` | `body (multipart/form-data)` | `integer` | No | Если не передан — время остаётся прежним. Обязательно, если итоговый send_type = TIME и время не сохранено в записи; для ONLINE не передавать, чтобы сохранить ожидание триггера |
| `send_type` | `body (multipart/form-data)` | `string` | No | Изменить триггер отправки: TIME — по времени, ONLINE — когда собеседник в сети или закончилась пауза уведомлений (только приватный чат) |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов. Если не передан — вложения остаются прежние; пустой массив — удалить все вложения |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, скрыть спойлером до нажатия (только фото и видео, кроме `as_document`). Задаёт флаги явно для всех вложений нового списка; без параметра флаги не меняются. |

### `POST` `/message/scheduled/{hash}/send`
**Operation ID**: `70a3b691922c81dcaf586477ae4d555d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-moderation"></a>
## Tag: Moderation

### `POST` `/moderation/verdict`
**Summary**: Приём вердикта асинхронной ML-модерации токсичности  
**Operation ID**: `036dd8c8320e7c65673d7a8c3a35f481`  

Внутренний callback от ML-воркера (Stage 2, асинхронная модерация токсичности). Аутентификация по общему секрету в заголовке X-Moderation-Secret. При токсичном вердикте сообщение скрывается постфактум.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `message_hash` | `body (application/json)` | `string` | Yes | Идентификатор сообщения |
| `toxic` | `body (application/json)` | `boolean` | Yes | Признано ли сообщение токсичным |
| `reason` | `body (application/json)` | `string` | No | Категория срабатывания (TOXICITY, INSULT, HARASSMENT, ...) |
| `score` | `body (application/json)` | `number` | No | Уверенность модели [0..1] |

---

<a id="tag-notice"></a>
## Tag: Notice

### `GET` `/notice`
**Summary**: Список оповещений  
**Operation ID**: `a4e7fb8c1357860dbbc469c4991402c3`  

### `POST` `/notice`
**Summary**: Добавление оповещения  
**Operation ID**: `0a11888eed2d62f388869763f5171585`  

Создаёт напоминание (`notice`) на указанную дату и возвращает `id` записи. Одновременно ассистент отправляет пользователю сообщение с текстом напоминания, а клиенту приходит событие `notice_add`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `description` | `body (multipart/form-data)` | `string` | Yes | Текст напоминания — непустая строка. Ограничений по длине нет: проверяется только непустота, пусто — `NOTICE_0002`. |
| `date` | `body (multipart/form-data)` | `integer` | Yes | Дата начала напоминания — unix timestamp в секундах (UTC). Пустое или нулевое значение — `NOTICE_0001`. |
| `tmp_key` | `body (multipart/form-data)` | `string` | No | Рандомный ключ клиента. Не является идентификатором: передается ассистенту, чтобы клиент сопоставил ответ со своим сообщением. |
| `message_hash` | `body (multipart/form-data)` | `string` | No | UUID сообщения, к которому привязывается напоминание. Нет доступа к сообщению — `NOTICE_0012`. Некорректный UUID трактуется как «не передано» и молча игнорируется, привязка не ставится. |
| `is_important` | `body (multipart/form-data)` | `boolean` | No | Важное напоминание (по умолчанию `false`): влияет на выдачу и уведомления. Любое значение, кроме `true` и `1`, трактуется как `false`. |

### `DELETE` `/notice/{hash}`
**Summary**: Отмена оповещения  
**Operation ID**: `2eafc411800fae734596d13b40289236`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/notice/{hash}`
**Summary**: Получение оповещения  
**Operation ID**: `f2ed1a9f45a0d4eb81cb7430eb4fa7cd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/notice/{hash}` *(DEPRECATED)*
**Summary**: Редактировать  
**Operation ID**: `3815ea2e7b73e92cc4e58110abca5f22`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `description` | `body (multipart/form-data)` | `string` | Yes |  |
| `date` | `body (multipart/form-data)` | `integer` | Yes | Дата начала (timestamp) |

### `PUT` `/notice/{hash}/finish`
**Summary**: Завершить оповещения  
**Operation ID**: `2c209eb086d554f01e7cfeb53b2fd87f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-pay"></a>
## Tag: Pay

### `GET` `/pay/company`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `d566285b424fdf52a0eb07b3d69e7326`  

Отдаёт тариф и остаток компании-работодателя пользователя. У пользователя Arena компании нет — `PAY_0057`.

### `GET` `/pay/company/document`
**Summary**: Список документов (счета/акты)  
**Operation ID**: `4a90709414f670615f1eac6ac7c18b50`  

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `server` | `body (multipart/form-data)` | `string` | Yes | Сервер хранения файлов |

### `GET` `/pay/company/inn/search`
**Summary**: Поиск компании по инн  
**Operation ID**: `ee9a196fa5e34c7f6f358a2970f88c74`  

Подсказки реквизитов по ИНН: возвращает массив найденных организаций. Ошибки за некорректный ИНН нет — при пустом или невалидном значении возвращается пустой массив (200).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `inn` | `query` | `string` | Yes | ИНН для поиска: 10 (юридическое лицо) или 12 (ИП/физическое лицо) цифр. Ведущий ноль сохраняется, поиск по ИНН регионов 01–09 работает. |

### `GET` `/pay/company/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `da968aa43d511d7e153a7f32264a06e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `promo_discount` | `query` | `string` | No | Промокод |

### `POST` `/pay/company/payment`
**Summary**: Создание оплаты  
**Operation ID**: `4419d2f71503a5f607b0948ea61c16c8`  

Создаёт платёж за тариф компании (оплата картой через YooKassa либо выставлением счёта) и возвращает ссылку для оплаты. Право — только у владельца и администратора компании, иначе `PAY_0016`. `period` — enum `Types-Pay-Period` (`ONE_MONTH`, `TWELVE_MONTH`); не передан или неизвестен — `PAY_0015`, а `ONE_MONTH` на тарифе `T_199` — `PAY_0051`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `period` | `body (multipart/form-data)` | `string` | Yes | Интервал оплаты |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card. Всё, что не `true`/`1`, приводится к `false`. |
| `bill` | `body (multipart/form-data)` | `boolean` | No | Создать оплату выставлением счёта. При `true` `test` игнорируется. Ошибки создания счёта: `PAY_0033`, `PAY_0032`, `PAY_0034`, `PAY_0031`. |
| `count_user` | `body (multipart/form-data)` | `integer` | No | Количество пользователей для расчёта стоимости. 0 или не передано — берётся текущее количество сотрудников компании. Любое другое значение должно быть не меньше текущего, иначе `PAY_0050`; верхней границы нет. |
| `promo_discount` | `body (multipart/form-data)` | `string` | No | Промокод. Лимитов по длине нет; невалидный промокод ошибки не вызывает — скидка просто не применяется. |

### `GET` `/pay/company/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `440ed736b6f1bc270c76496c5f7dfe30`  

### `POST` `/pay/company/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `0a6a0a845ab7ab6ef781ca58bac2f1dd`  

Привязка новой банковской карты: создаёт привязочный платёж через YooKassa и возвращает ссылку для подтверждения. Право — только у владельца и администратора компании, иначе `PAY_0016`. Других полей у метода нет: ИНН и реквизиты ЭДО задаются отдельно (POST /pay/company/payment/method/bill, PUT /pay/company/payment/method/{hash}/edo).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card. Всё, что не `true`/`1`, приводится к `false`. |

### `POST` `/pay/company/payment/method/bill`
**Summary**: Создание метода оплаты  
**Operation ID**: `5bd25e6e3fd805bb17bfa327e614a5a2`  

Добавляет способ оплаты «счёт» (реквизиты организации) и возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0024`. Реквизиты с таким ИНН уже добавлены — `PAY_0035`. Ограничений по длине у полей реквизитов нет.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | Yes | Наименование организации: непустая строка, иначе `PAY_0025`. Верхней границы длины нет. |
| `inn` | `body (multipart/form-data)` | `string` | Yes | ИНН: 10 цифр (юридическое лицо) или 12 цифр (ИП/физическое лицо). Пустое или не соответствующее формату значение — `PAY_0026`. Ведущий ноль сохраняется. |
| `kpp` | `body (multipart/form-data)` | `string` | No | КПП: 9 цифр, для ИП и физлиц не требуется. Необязательное: значение не проверяется, `PAY_0027` не возвращается. Ведущий ноль сохраняется. |
| `ogrn` | `body (multipart/form-data)` | `string` | Yes | ОГРН: 13 цифр (юридическое лицо) или 15 цифр (ИП). Пустое или не соответствующее формату значение — `PAY_0028`. Ведущий ноль сохраняется. |
| `management` | `body (multipart/form-data)` | `string` | No | Директор / подписант. Ограничений по длине и формату нет. |
| `address` | `body (multipart/form-data)` | `string` | No | Юридический адрес. Ограничений по длине и формату нет. |

### `DELETE` `/pay/company/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `17ec4f4441a3ac957fb97b9f66bae296`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/pay/company/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `750f58605ca6e81e82bbd57844794920`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/pay/company/payment/method/{hash}/edo`
**Summary**: Удалить отметку edo  
**Operation ID**: `5b9b25adb898ee5c67fc6774fcd5081e`  

Снимает у способа оплаты отметку ЭДО (очищает `edo`) и уведомляет владельца и администраторов компании. Возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0052`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID способа оплаты. Несуществующий или чужой способ оплаты — `PAY_0053`. |

### `PUT` `/pay/company/payment/method/{hash}/edo`
**Summary**: Поставить отметку edo  
**Operation ID**: `b837aaabf07df10ddd404e394999627c`  

Ставит способу оплаты отметку ЭДО (идентификатор компании в системе электронного документооборота) и уведомляет владельца и администраторов компании. Возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0052`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID способа оплаты. Несуществующий или чужой способ оплаты — `PAY_0053`. |
| `edo` | `body (multipart/form-data)` | `string` | Yes | Идентификатор компании в системе ЭДО: непустая строка, иначе `PAY_0054`. Формат и длина не проверяются — ограничений по длине нет. |

### `DELETE` `/pay/company/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `d0935661f7f463c04679602a853c9c86`  

### `PUT` `/pay/company/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `cb04ef43bf0e462d173d71743f60653b`  

### `DELETE` `/pay/company/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `0271a31886153d9fe08182637dddae6e`  

### `GET` `/pay/company/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `83b468b1dc72e549f84215fd0ddb1dcb`  

### `GET` `/pay/company/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `51a5a934b0711b365e79d70d19599068`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |

### `GET` `/pay/user`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `5d84cfc190603ccdd6de7eb0b4b08061`  

### `GET` `/pay/user/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `d1a238fc771b8e6dc1435419dee76550`  

### `POST` `/pay/user/payment`
**Summary**: Создание оплаты  
**Operation ID**: `2061cc45e9d1427c9ce9163de7a503f5`  

Создание счёта Lenza Plus. Пользователям Бизнеса (состоящим в компании) недоступен — `PAY_0059`, Plus подключается только на Арене.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `period` | `body (multipart/form-data)` | `string` | Yes | Интервал оплаты |

### `GET` `/pay/user/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `24b7341fbd530a1dc388b5c84b32a858`  

### `POST` `/pay/user/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `20a0bbbc7a5a748316ec9302f0b044c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card |

### `DELETE` `/pay/user/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `68ddea059417079d5f96efd86d620477`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/pay/user/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `3a01dcb16e5cd32753396f5384bc8b12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/pay/user/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `1a48415443b57e41619c0662dc43d2cd`  

### `PUT` `/pay/user/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `57e3e717238b8b8a6551d06ca2d4aaef`  

### `DELETE` `/pay/user/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `23d66348926b2cc337ddf47df68b9d05`  

### `GET` `/pay/user/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `c07dcef097318b526f8382cf79ce9a8a`  

### `GET` `/pay/user/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `45f4fadad174106f0d8e88fbff8756b4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |

### `POST` `/pay/webhook`
**Summary**: Оповещение об оплате от кассы (Служебный метод!)  
**Operation ID**: `996b7a156a990eb45a7d8fb6d7db63a1`  

Оповещение об оплате от кассы

---

<a id="tag-pay-company"></a>
## Tag: Pay_Company

### `GET` `/pay/company`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `d566285b424fdf52a0eb07b3d69e7326`  

Отдаёт тариф и остаток компании-работодателя пользователя. У пользователя Arena компании нет — `PAY_0057`.

### `GET` `/pay/company/document`
**Summary**: Список документов (счета/акты)  
**Operation ID**: `4a90709414f670615f1eac6ac7c18b50`  

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `server` | `body (multipart/form-data)` | `string` | Yes | Сервер хранения файлов |

### `GET` `/pay/company/inn/search`
**Summary**: Поиск компании по инн  
**Operation ID**: `ee9a196fa5e34c7f6f358a2970f88c74`  

Подсказки реквизитов по ИНН: возвращает массив найденных организаций. Ошибки за некорректный ИНН нет — при пустом или невалидном значении возвращается пустой массив (200).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `inn` | `query` | `string` | Yes | ИНН для поиска: 10 (юридическое лицо) или 12 (ИП/физическое лицо) цифр. Ведущий ноль сохраняется, поиск по ИНН регионов 01–09 работает. |

### `GET` `/pay/company/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `da968aa43d511d7e153a7f32264a06e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `promo_discount` | `query` | `string` | No | Промокод |

### `POST` `/pay/company/payment`
**Summary**: Создание оплаты  
**Operation ID**: `4419d2f71503a5f607b0948ea61c16c8`  

Создаёт платёж за тариф компании (оплата картой через YooKassa либо выставлением счёта) и возвращает ссылку для оплаты. Право — только у владельца и администратора компании, иначе `PAY_0016`. `period` — enum `Types-Pay-Period` (`ONE_MONTH`, `TWELVE_MONTH`); не передан или неизвестен — `PAY_0015`, а `ONE_MONTH` на тарифе `T_199` — `PAY_0051`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `period` | `body (multipart/form-data)` | `string` | Yes | Интервал оплаты |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card. Всё, что не `true`/`1`, приводится к `false`. |
| `bill` | `body (multipart/form-data)` | `boolean` | No | Создать оплату выставлением счёта. При `true` `test` игнорируется. Ошибки создания счёта: `PAY_0033`, `PAY_0032`, `PAY_0034`, `PAY_0031`. |
| `count_user` | `body (multipart/form-data)` | `integer` | No | Количество пользователей для расчёта стоимости. 0 или не передано — берётся текущее количество сотрудников компании. Любое другое значение должно быть не меньше текущего, иначе `PAY_0050`; верхней границы нет. |
| `promo_discount` | `body (multipart/form-data)` | `string` | No | Промокод. Лимитов по длине нет; невалидный промокод ошибки не вызывает — скидка просто не применяется. |

### `GET` `/pay/company/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `440ed736b6f1bc270c76496c5f7dfe30`  

### `POST` `/pay/company/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `0a6a0a845ab7ab6ef781ca58bac2f1dd`  

Привязка новой банковской карты: создаёт привязочный платёж через YooKassa и возвращает ссылку для подтверждения. Право — только у владельца и администратора компании, иначе `PAY_0016`. Других полей у метода нет: ИНН и реквизиты ЭДО задаются отдельно (POST /pay/company/payment/method/bill, PUT /pay/company/payment/method/{hash}/edo).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card. Всё, что не `true`/`1`, приводится к `false`. |

### `POST` `/pay/company/payment/method/bill`
**Summary**: Создание метода оплаты  
**Operation ID**: `5bd25e6e3fd805bb17bfa327e614a5a2`  

Добавляет способ оплаты «счёт» (реквизиты организации) и возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0024`. Реквизиты с таким ИНН уже добавлены — `PAY_0035`. Ограничений по длине у полей реквизитов нет.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | Yes | Наименование организации: непустая строка, иначе `PAY_0025`. Верхней границы длины нет. |
| `inn` | `body (multipart/form-data)` | `string` | Yes | ИНН: 10 цифр (юридическое лицо) или 12 цифр (ИП/физическое лицо). Пустое или не соответствующее формату значение — `PAY_0026`. Ведущий ноль сохраняется. |
| `kpp` | `body (multipart/form-data)` | `string` | No | КПП: 9 цифр, для ИП и физлиц не требуется. Необязательное: значение не проверяется, `PAY_0027` не возвращается. Ведущий ноль сохраняется. |
| `ogrn` | `body (multipart/form-data)` | `string` | Yes | ОГРН: 13 цифр (юридическое лицо) или 15 цифр (ИП). Пустое или не соответствующее формату значение — `PAY_0028`. Ведущий ноль сохраняется. |
| `management` | `body (multipart/form-data)` | `string` | No | Директор / подписант. Ограничений по длине и формату нет. |
| `address` | `body (multipart/form-data)` | `string` | No | Юридический адрес. Ограничений по длине и формату нет. |

### `DELETE` `/pay/company/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `17ec4f4441a3ac957fb97b9f66bae296`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/pay/company/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `750f58605ca6e81e82bbd57844794920`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/pay/company/payment/method/{hash}/edo`
**Summary**: Удалить отметку edo  
**Operation ID**: `5b9b25adb898ee5c67fc6774fcd5081e`  

Снимает у способа оплаты отметку ЭДО (очищает `edo`) и уведомляет владельца и администраторов компании. Возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0052`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID способа оплаты. Несуществующий или чужой способ оплаты — `PAY_0053`. |

### `PUT` `/pay/company/payment/method/{hash}/edo`
**Summary**: Поставить отметку edo  
**Operation ID**: `b837aaabf07df10ddd404e394999627c`  

Ставит способу оплаты отметку ЭДО (идентификатор компании в системе электронного документооборота) и уведомляет владельца и администраторов компании. Возвращает `true`. Право — только у владельца и администратора компании, иначе `PAY_0052`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID способа оплаты. Несуществующий или чужой способ оплаты — `PAY_0053`. |
| `edo` | `body (multipart/form-data)` | `string` | Yes | Идентификатор компании в системе ЭДО: непустая строка, иначе `PAY_0054`. Формат и длина не проверяются — ограничений по длине нет. |

### `DELETE` `/pay/company/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `d0935661f7f463c04679602a853c9c86`  

### `PUT` `/pay/company/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `cb04ef43bf0e462d173d71743f60653b`  

### `DELETE` `/pay/company/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `0271a31886153d9fe08182637dddae6e`  

### `GET` `/pay/company/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `83b468b1dc72e549f84215fd0ddb1dcb`  

### `GET` `/pay/company/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `51a5a934b0711b365e79d70d19599068`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |

---

<a id="tag-pay-user"></a>
## Tag: Pay_User

### `GET` `/pay/user`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `5d84cfc190603ccdd6de7eb0b4b08061`  

### `GET` `/pay/user/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `d1a238fc771b8e6dc1435419dee76550`  

### `POST` `/pay/user/payment`
**Summary**: Создание оплаты  
**Operation ID**: `2061cc45e9d1427c9ce9163de7a503f5`  

Создание счёта Lenza Plus. Пользователям Бизнеса (состоящим в компании) недоступен — `PAY_0059`, Plus подключается только на Арене.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `period` | `body (multipart/form-data)` | `string` | Yes | Интервал оплаты |

### `GET` `/pay/user/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `24b7341fbd530a1dc388b5c84b32a858`  

### `POST` `/pay/user/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `20a0bbbc7a5a748316ec9302f0b044c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `test` | `body (multipart/form-data)` | `boolean` | No | Тестовая касса (Без физического списания) https://yookassa.ru/developers/payment-acceptance/testing-and-going-live/testing?lang=ru#test-bank-card |

### `DELETE` `/pay/user/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `68ddea059417079d5f96efd86d620477`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/pay/user/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `3a01dcb16e5cd32753396f5384bc8b12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/pay/user/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `1a48415443b57e41619c0662dc43d2cd`  

### `PUT` `/pay/user/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `57e3e717238b8b8a6551d06ca2d4aaef`  

### `DELETE` `/pay/user/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `23d66348926b2cc337ddf47df68b9d05`  

### `GET` `/pay/user/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `c07dcef097318b526f8382cf79ce9a8a`  

### `GET` `/pay/user/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `45f4fadad174106f0d8e88fbff8756b4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |

---

<a id="tag-profile"></a>
## Tag: Profile

### `GET` `/profile`
**Summary**: Ваш профиль  
**Operation ID**: `223fa9fd8630512d6dfdff88984daefd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Дата обновления. Вернет полный профиль если дата меньше дате по базе |

### `GET` `/profile.getLangList`
**Operation ID**: `6f5c280e0c6a98f35ccb917847a78a4d`  

### `PUT` `/profile.set`
**Summary**: Изменить профиль  
**Operation ID**: `a83f8681200d04ffa5a8dc4fae39b833`  

Частичное обновление профиля: обновляется только то поле, которое передано, `null` поле не трогается. Возвращает обновлённый профиль целиком; он же рассылается событием `setProfile`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `body (multipart/form-data)` | `string` | No | Имя. Не более 50 символов; значение длиннее не отклоняется, но сохраняется усечённым до 50. |
| `surname` | `body (multipart/form-data)` | `string` | No | Фамилия. Не более 50 символов; значение длиннее не отклоняется, но сохраняется усечённым до 50. |
| `avatar_id` | `body (multipart/form-data)` | `string` | No | Не поддерживается: параметр принимается, но никуда не записывается — значение в профиле не меняется. Аватар устанавливается методом `PUT /profile.setAvatar`. |
| `about` | `body (multipart/form-data)` | `string` | No | «О себе». Не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Тот же текст можно задать через `PUT /profile.setAbout`. |
| `birthday` | `body (multipart/form-data)` | `string` | No | Дата рождения, формат `YYYY-MM-DD` (пример 2022-06-16). Пустое значение не сохраняется. То же значение дублируется в полях профиля. |
| `social_networks` | `body (multipart/form-data)` | `string` | No | JSON-объект `{"facebook":"","instagram":"","linkedIn":""}`. Пустой объект не сохраняется; неизвестные ключи отбрасываются. |
| `who_see_birthday` | `body (multipart/form-data)` |  | No | Кто может видеть дату рождения. Неизвестное значение молча приводится к значению по умолчанию, ошибки нет. |
| `who_see_phone` | `body (multipart/form-data)` |  | No | Кто может видеть номер телефона. Неизвестное значение молча приводится к значению по умолчанию, ошибки нет. |
| `who_see_email` | `body (multipart/form-data)` |  | No | Кто может видеть email. Неизвестное значение молча приводится к значению по умолчанию, ошибки нет. |
| `who_see_location` | `body (multipart/form-data)` |  | No | Кто может видеть геолокацию. Неизвестное значение молча приводится к значению по умолчанию, ошибки нет. |

### `PUT` `/profile.setAbout`
**Summary**: Информация о себе  
**Operation ID**: `ea581045fb0e9be1f21a82907266e17c`  

Записывает текст «О себе» в профиль. Возвращает `true`; обновлённый профиль рассылается событием `setProfile`. Тот же результат достижим через `PUT /profile.set` полем `about`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `content` | `query` | `string` | Yes | Текст «О себе». Не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. Параметр обязателен: без него — 400 с `errMsg: content is null` и без `errCode`. |

### `PUT` `/profile.setAvatar` *(DEPRECATED)*
**Operation ID**: `941094b6643d197cc87f681a57776742`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `avatar_id` | `query` | `string` | Yes |  |

### `PUT` `/profile.setBirthday`
**Operation ID**: `ecd74e43d6bd5085e1611bed824db4b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `string` | No | example 2022-06-16 |

### `PUT` `/profile.setDisabledViewPhone`
**Operation ID**: `0e31d1acac695a0f74047792acfd9718`  

### `PUT` `/profile.setEmail`
**Summary**: Email assignments  
**Operation ID**: `6e30a94eb82aba868bc4468d4225506f`  

Смена email в два шага: без `code` на адрес отправляется код подтверждения, с `code` — проверяется и записывается новый адрес. Возвращает `true` при успехе; при неверном коде возвращается тело `{"type":1,"count":N}` (осталось попыток) или `{"type":2,"count":0}`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | Yes | Новый email. Приводится к нижнему регистру, HTML-теги и пробелы по краям снимаются. Не длиннее 64 символов — иначе `PROFILE_0060`. Формат: локал@домен.ТЛД, ТЛД 2–6 символов, кириллица допустима и в локале, и в домене — поэтому `format: email` не указывается: он отклонял бы допустимые здесь адреса. |
| `code` | `query` | `string` | No | Код подтверждения из письма. Обязателен для финальной записи: без него запрос только отправляет код. Длина кода этим методом не проверяется. Неверный код — не errCode, а тело ответа с числом оставшихся попыток. |

### `PUT` `/profile.setEnabledViewPhone`
**Operation ID**: `b76871c34317ed3154a6e7aec3134afe`  

### `PUT` `/profile.setLang`
**Operation ID**: `17687284d6d796b4d3af24c2e57d02e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `lang` | `query` | `string` | Yes |  |

### `GET` `/profile.setLoginCheck`
**Operation ID**: `9fc91d363139b175a158f6666d87ec2f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `login` | `query` | `string` | Yes |  |

### `PUT` `/profile.setName`
**Operation ID**: `f7207ec3e8932ec8d5d359272c3e9725`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `query` | `string` | Yes |  |
| `surname` | `query` | `string` | Yes |  |

### `PUT` `/profile.setOffNotificationMiniature`
**Operation ID**: `e7fc8c04c27e3ad5fdf5a11e45d0d366`  

### `PUT` `/profile.setOffNotificationSound`
**Operation ID**: `9fd68883886735853ecd1f5af9f62cd6`  

### `PUT` `/profile.setOffNotificationView`
**Operation ID**: `b8030a0462abb2fc6e657556ee8b3b61`  

### `PUT` `/profile.setOnNotificationMiniature`
**Operation ID**: `4041d8a14214c0bf02b105b14231dcf2`  

### `PUT` `/profile.setOnNotificationSound`
**Operation ID**: `f0939c7a7371ee455d5eab78df8f6971`  

### `PUT` `/profile.setOnNotificationView`
**Operation ID**: `fb73ed2c3f4f54e69a8fb194b2c59c6a`  

### `PUT` `/profile.setPrivacy`
**Summary**: To confirm friendship (allowed / not allowed)  
**Operation ID**: `d1fe01a2b90b1cf66c89b9a1cd20017b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `privacy` | `query` | `boolean` | Yes |  |

### `PUT` `/profile.setSocialNetworks`
**Operation ID**: `baac640705757c90c668f14de43ee927`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item` | `query` | `string` | No | {"facebook":"","instagram":"","linkedIn":""} |

### `GET` `/profile/account`
**Summary**: List my all account from email  
**Operation ID**: `12adfc6e18167a31b3505e9b57aa06b4`  

### `PATCH` `/profile/appearance`
**Summary**: Сохранить оформление профиля одним запросом  
**Operation ID**: `a69d65955d11a83931ed329da7d848d5`  

Опущенные поля сохраняются. Null снимает украшение, стиль или баннер. Файлы загружаются заранее. В ответе обновлённый профиль.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `appearance` | `body (application/json)` | `object` | Yes |  |

### `DELETE` `/profile/avatar/{hash}`
**Summary**: Удалить аватарку  
**Operation ID**: `29c0ac39ced110e5be9fbba5372dca20`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки |

### `POST` `/profile/avatar/{hash}`
**Summary**: Добавить аватарку в профиль  
**Operation ID**: `4fdbdb97f9847068f2b6caa9a5ee10c0`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |

### `PUT` `/profile/avatar/{hash}`
**Summary**: Установка активной аватарки если она уже была загружена  
**Operation ID**: `07ba93fa7795c224f6843fcf27b813b0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |

### `DELETE` `/profile/banner`
**Summary**: Снять баннер профиля  
**Operation ID**: `63ee593a88a08e836dce38c96fcf8ddc`  

Снимает активный файл баннера. Снятие доступно всегда, в том числе на FREE: баннер «доживает» до возврата тарифа. Файл остаётся в таблице до сбора мусора

### `POST` `/profile/banner/apply`
**Summary**: Применить файл баннера профиля  
**Operation ID**: `0be66fa1a9fdaac2bec27d9d00761332`  

Применяет загруженный файл баннера профиля. Баннер должен принадлежать текущему пользователю; применение файла доступно только платному тарифу, на FREE доступен только HEX-цвет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `banner_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PUT` `/profile/banner/color`
**Summary**: Задать HEX-цвет баннера профиля  
**Operation ID**: `71556842a9465a12914e0e23522debab`  

Задаёт HEX-цвет баннера профиля — платное оформление, доступен только на платном тарифе (снять цвет можно и без тарифа). Формат строго #RRGGBB, сокращение #RGB не принимается. Пустое или отсутствующее значение снимает цвет

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `color` | `body (multipart/form-data)` | `string` | No | HEX-цвет вида #RRGGBB; пусто — снять цвет |

### `PUT` `/profile/birthday/visible`
**Summary**: Изменить видимость даты рождения  
**Operation ID**: `d2446b049f545d9caed587b86828eee3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_see` | `query` | `Ref: Types-User-Who-See-Birthday` | Yes | Кто может видеть дату рождения |

### `PUT` `/profile/call/who_can` *(DEPRECATED)*
**Summary**: Настройка кто может вам звонить и приглашать в звонок  
**Operation ID**: `8dd174650072fb908653a24ffce1c128`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who` | `query` | `Ref: Types-User-Who-Can-Call-You` | Yes |  |

### `PUT` `/profile/city`
**Summary**: Установить город  
**Operation ID**: `03c91c59efa12f97d5bf121c3e099a98`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | UUID города из метода список городов |

### `PUT` `/profile/city/manual`
**Summary**: Установить город вручную  
**Operation ID**: `52762b0b95477bdb85a00ffa74df766b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `GET` `/profile/count_unread`
**Summary**: Кол-во новых сообщений  
**Operation ID**: `08ea7b46a07dd2e59f4d65d49ad85c68`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `info` | `query` | `boolean` | No | Полная информация |

### `GET` `/profile/count_unread/accounts`
**Summary**: Кол-во новых сообщений по всем аккаунтам устройства  
**Operation ID**: `b54b09c234e0afe95b38cdf5959522df`  

Счётчики /profile/count_unread (без info) по каждому аккаунту из refresh-cookie этого устройства — вместо опроса /profile/count_unread по каждому неактивному аккаунту. refresh берётся из cookie либо параметра refresh (клиенты без cookie). Аккаунты с отозванной сессией в ответ не попадают. Активный аккаунт должен входить в тот же refresh.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `refresh` | `query` | `string` | No | refresh-токен, если его нет в cookie |

### `POST` `/profile/delete/confirm`
**Summary**: Подтвердить удаление аккаунта  
**Operation ID**: `f020418fe5d0813f4abf485a4d3c76fc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `body (multipart/form-data)` | `string` | Yes | Код подтверждения |

### `POST` `/profile/delete/request`
**Summary**: Запросить удаление аккаунта  
**Operation ID**: `c1b3358c73c54d104122a74321f32f96`  

### `DELETE` `/profile/display_name_style`
**Summary**: Сбросить стиль отображаемого имени  
**Operation ID**: `430eb1d4235600ed2b0a892565a97c9d`  

Сбрасывает стиль отображаемого имени: имя снова рендерится штатным шрифтом и штатным цветом. Повторный сброс возвращает тот же ответ

### `PUT` `/profile/display_name_style`
**Summary**: Сохранить стиль отображаемого имени  
**Operation ID**: `c950c56c7b0e1fd6c01f63a164b05d1a`  

Сохраняет глобальный стиль отображаемого имени: ключ шрифта, ключ эффекта и упорядоченную палитру. Бэкенд хранит только идентификаторы и цвета — гарнитуры и рендер эффектов на клиенте. Число цветов зависит от эффекта: solid — 0 или 1, gradient — 2, neon/toon/pop — 1, gummy — 4, prism — 5. HEX вида #RRGGBB, сохраняется в верхнем регистре, порядок и повторы значимы. Стиль применяется к уже выбранному отображаемому имени, включая локальный ник в Арене. Стиль платный: шрифт, эффект и цвет доступны с PLUS учётной записи или платного тарифа компании. Сброс — font: null или DELETE метода — доступен всегда

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `font` | `body (application/json)` |  | Yes | Ключ шрифта; default — штатный шрифт, совместим с любым эффектом. null снимает стиль целиком (effect и colors в этом запросе не разбираются) — сброс доступен и без тарифа |
| `effect` | `body (application/json)` | `string` | Yes | Ключ эффекта отображаемого имени |
| `colors` | `body (application/json)` | Array of `string` | Yes | Упорядоченная палитра; [] — штатный цвет текста (только для solid) |

### `DELETE` `/profile/emoji_status`
**Summary**: Удаление текущего статуса  
**Operation ID**: `30bb9dacff652e3d48e5e6849a69cb74`  

### `GET` `/profile/emoji_status`
**Summary**: Список базовых статусов + recent  
**Operation ID**: `08db416d6aca4a572530dc3b3c2ff0ac`  

### `PUT` `/profile/emoji_status`
**Summary**: Установить новый статус  
**Operation ID**: `6a7549d6e0c593ea463530e4f646f69a`  

Создаёт emoji-статус текущего пользователя и возвращает его объект. При `add_history=true` (по умолчанию) дубли того же emoji и заголовка удаляются из истории, новый статус встаёт первым. Обновлённый профиль и настройки уведомлений рассылаются событиями `setProfile` и `USER_NOTIFICATION_CHANGE`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `body (multipart/form-data)` | `string` | No | Ключ существующего статуса — используется клиентом для обновления/замены записи. Новому статусу ключ выдаётся на стороне клиента: принимается как есть, ошибок за формат или повтор ключа нет. |
| `emoji` | `body (multipart/form-data)` | `string` | No | Символ emoji. Обязателен, если не передан `emoji_path`: при пустых `emoji` и `emoji_path` — `PROFILE_0079`. Содержимое не проверяется: сохраняется ровно то, что передано. |
| `title` | `body (multipart/form-data)` | `string` | Yes | Название статуса, непустая строка. Пустое или отсутствующее значение — `PROFILE_0080`. Ограничений по длине нет. |
| `time` | `body (multipart/form-data)` | `integer` | No | Timestamp (UTC), до какого момента действует статус. Только при `time_type=CUSTOM`, иначе значение сохраняется, но не влияет на срок. Если передан прошедший момент, он молча подменяется на текущий + 1800 секунд (30 минут) — ошибки нет. |
| `time_type` | `body (multipart/form-data)` |  | No | Тип длительности статуса: `MIN_30`, `HOUR_1`, `HOUR_4`, `BEFORE_TOMORROW`, `BEFORE_NEXT_WEEK`, `CUSTOM`, `NOT_REMOVE`. Пустое, неизвестное или `null` значение молча приводится к `NOT_REMOVE` (ошибки нет). Для `CUSTOM` обязателен `time`, иначе `PROFILE_0081`. |
| `add_history` | `body (multipart/form-data)` | `boolean` | No | Добавить статус в историю статусов (дубли того же эмодзи и заголовка заменяются) |
| `emoji_path` | `body (multipart/form-data)` | `string` | No | Путь к кастомной картинке статуса — альтернатива `emoji`. Достаточно передать либо `emoji`, либо `emoji_path`. |

### `PATCH` `/profile/field`
**Summary**: Запись значений полей профиля пользователя  
**Operation ID**: `5916534d39eca5bfa7776911ab8d370f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `field` | `body (multipart/form-data)` | `string` | Yes |  |
| `value` | `body (multipart/form-data)` | `string` | Yes | Значение поля, не более 200 символов (для TEXT и LINK). Пустая строка или null — очистить поле |

### `PATCH` `/profile/fields`
**Summary**: Запись значений полей профиля пользователя  
**Operation ID**: `4fc4696fd3a42cf44a2280f9a8f99b3f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `values` | `body (multipart/form-data)` | `string` | No | Значения полей в формате JSON: {"field_id": "value"}. Каждое значение не более 200 символов (для TEXT и LINK) |

### `POST` `/profile/greetings_video_viewed/mobile` *(DEPRECATED)*
**Operation ID**: `ec62a626c803eeeeae26366c46d93be0`  

### `POST` `/profile/greetings_video_viewed/web` *(DEPRECATED)*
**Operation ID**: `963a8f7aec187178cde1fd9b1cb36a4d`  

### `PUT` `/profile/job_position`
**Summary**: Редактирование должности  
**Operation ID**: `6b4777fba8a82d9a000212c61b9fda12`  

Записывает должность в профиль. Возвращает `true`. Параметр обязателен: если `content` не передан — `PROFILE_0067`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `content` | `body (multipart/form-data)` | `string` | No | Должность. Не более 200 символов; значение длиннее не отклоняется, но сохраняется усечённым до 200. Пустая строка допустима: она очищает должность. |

### `PUT` `/profile/login`
**Summary**: Сменить логин пользователя  
**Operation ID**: `ca956a8562d2037d2ce5f225c5caeb14`  

Меняет логин текущего пользователя и фиксирует дату смены. Возвращает `true`; обновлённый профиль приходит отдельным событием `setProfile`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes | Новый логин. После санитизации остаются только символы `[a-z0-9_]`: всё остальное заменяется на «_», идущие подряд «_» схлопываются в один, часть строки после «@» отбрасывается, регистр приводится к нижнему. Регистр и замена символов — не ошибка: значение молча переписывается. Не отклоняется, а заменяется также пустой/короткий ввод: если после санитизации осталось 3 символа и меньше, логин генерируется заново и приходит `PROFILE_0035`. Не длиннее 1000 символов; значение длиннее не отклоняется, но целиком не сохраняется. |

### `PUT` `/profile/nickname`
**Summary**: Изменить никнейм  
**Operation ID**: `495ef037213c7f981c243b8835b2d139`  

Записывает никнейм и возвращает обновлённый профиль. Тот же профиль рассылается событием `setProfile`, настройки уведомлений — событием `USER_NOTIFICATION_CHANGE`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes | Никнейм. От 2 до 80 символов: значение длиннее 80 или короче 2 символов отклоняется с `PROFILE_0040`; пустое значение проходит и никнейм очищает. |

### `PUT` `/profile/offline_mode`
**Summary**: Установить offline_mode  
**Operation ID**: `f82d9ebde1afd609e25b6583c886c2ad`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |

### `PATCH` `/profile/onboarding`
**Summary**: Установить настройки onboarding  
**Operation ID**: `29e25b1092cda8c7154d2e909cdcaff6`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `web` | `body (multipart/form-data)` | `boolean` | No |  |
| `mobile` | `body (multipart/form-data)` | `boolean` | No |  |
| `greetings_video_web` | `body (multipart/form-data)` | `boolean` | No |  |
| `greetings_video_mobile` | `body (multipart/form-data)` | `boolean` | No |  |
| `boosted` | `body (multipart/form-data)` | `boolean` | No |  |
| `hint_voice` | `body (multipart/form-data)` | `boolean` | No |  |
| `hint_text` | `body (multipart/form-data)` | `boolean` | No |  |

### `POST` `/profile/onboarding/boosted` *(DEPRECATED)*
**Operation ID**: `8e9b9cde2fa5de71871e7d5187386a3e`  

### `POST` `/profile/onboarding/mobile` *(DEPRECATED)*
**Operation ID**: `793ec4e8a46193906a675579f5a56359`  

### `POST` `/profile/onboarding/web` *(DEPRECATED)*
**Operation ID**: `409c3eb87ef31cf1ed3aa472771109a4`  

### `DELETE` `/profile/pause_notifications_before`
**Summary**: Удалить pause_notifications_before  
**Operation ID**: `ed57e1ed0757bcb9f9cb1912b321a2e7`  

### `PUT` `/profile/pause_notifications_before`
**Summary**: Установить pause_notifications_before  
**Operation ID**: `1367a00706c9dba1eb26830ba559db01`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `body (multipart/form-data)` | `string` | No |  |
| `time` | `body (multipart/form-data)` | `integer` | No | Время timestamp до которого будет действовать(только при type: CUSTOM) |

### `PUT` `/profile/pause_notifications_custom`
**Summary**: Установить pause_notifications_custom  
**Operation ID**: `fc5efd3f79fe116eda424be473b7f496`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `body (multipart/form-data)` | `string` | Yes |  |
| `items` | `body (multipart/form-data)` | `object` | No | При типе CUSTOM используем все поля кроме all.  При остальных типах (кроме DISABLED) используем all |

### `PUT` `/profile/phone` *(DEPRECATED)*
**Summary**: Set phone  
**Operation ID**: `3152e2284b5e79a94337393424ac3fcf`  

Устаревший способ записать телефон: значение сохраняется и дублируется в полях профиля. Возвращает `true`; обновлённый профиль приходит событием `setProfile`. Новым клиентам использовать `PUT /profile/fields`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `phone` | `query` | `string` | Yes | Телефон. Нецифровые символы отбрасываются, поэтому сохраняется только последовательность цифр. Ожидается 10–12 цифр: ведущая 8 при 11 цифрах и связка 78 при 12 цифрах нормализуются в 7. Пустое значение не отклоняется по формату — ошибка только если параметр не передан вовсе. Не длиннее 60 символов; значение длиннее не отклоняется, но целиком не сохраняется. |

### `PUT` `/profile/phone/visible`
**Operation ID**: `7366bfad3952f7c2e407c4aca5e7f995`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_see` | `query` | `Ref: Types-User-Who-See-Phone` | Yes | Кто может видеть номер телефона |

### `PUT` `/profile/search/visible`
**Operation ID**: `aabf918a5236aef9ed826924049476c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-User-Global-Search` | Yes | Отображение в поиске |

### `PATCH` `/profile/settings/advanced`
**Summary**: Установить настройку advanced  
**Operation ID**: `08b6fa4cc1dd64ad89dacc4227b1bae2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show_avatar_channel` | `query` | `boolean` | No |  |
| `show_avatar_private_chat` | `query` | `boolean` | No |  |
| `display_chat_mention_list_up` | `query` | `boolean` | No |  |
| `display_chat_muted_list_up` | `query` | `boolean` | No |  |
| `post_private_chat_online_section_up` | `query` | `boolean` | No |  |
| `post_external_private_chat_other_section` | `query` | `boolean` | No |  |
| `separate_section_opened_closed_channel` | `query` | `boolean` | No |  |
| `send_message_by_enter` | `query` | `boolean` | No |  |
| `offline_indicator` | `query` | `boolean` | No |  |
| `voice_transcription` | `query` | `boolean` | No |  |
| `link_preview` | `query` | `boolean` | No |  |
| `collapse_long_messages` | `query` | `boolean` | No |  |
| `show_idle_status` | `query` | `boolean` | No | Показывать статус «Отошёл» |

### `PUT` `/profile/settings/advanced` *(DEPRECATED)*
**Summary**: Установить настройку advanced  
**Operation ID**: `3d7985c9b5e4a0e5876f4525f95ae896`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show_avatar_channel` | `query` | `boolean` | No |  |
| `show_avatar_private_chat` | `query` | `boolean` | No |  |
| `display_chat_mention_list_up` | `query` | `boolean` | No |  |
| `display_chat_muted_list_up` | `query` | `boolean` | No |  |
| `post_private_chat_online_section_up` | `query` | `boolean` | No |  |
| `post_external_private_chat_other_section` | `query` | `boolean` | No |  |
| `separate_section_opened_closed_channel` | `query` | `boolean` | No |  |
| `send_message_by_enter` | `query` | `boolean` | No |  |
| `offline_indicator` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/home/hide_private_chats`
**Operation ID**: `126d2b49afedc6042fc70fca881d445a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/home/preview`
**Operation ID**: `7a4ad2c57565b8ee462116c70e0bfe22`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/home/show_counter_icon`
**Operation ID**: `b6246f92358812ea98f0bb41ded1bbae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/home/show_thread`
**Operation ID**: `61ff41553ec4adda639d2fc8103bf3d9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/home/sort`
**Summary**: Изменение сортировки главной страницы  
**Operation ID**: `50110a68d36ccafa39947d344bae7bdf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Home-Sort` | Yes | Значение |

### `PUT` `/profile/settings/home/sort_unread_to_up`
**Operation ID**: `f5ab24d709bf4baf92c7de03934c6018`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |

### `PATCH` `/profile/settings/hotkeys`
**Summary**: Установить настройку hotkeys  
**Operation ID**: `ab584f08e8d63013a947cc0f670c5ee5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `call_micro_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения микрофона |
| `call_micro_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_micro_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_sound_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения звука |
| `call_sound_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_sound_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_video_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения видео |
| `call_video_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_video_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_end_enable` | `query` | `boolean` | No | Включена ли функция покидания звонка |
| `call_end_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_end_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `search_enable` | `query` | `boolean` | No | Включена ли функция открытия поиска |
| `search_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `search_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `change_lang_enable` | `query` | `boolean` | No | Включена ли функция смены языка |
| `change_lang_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `change_lang_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `change_bubble_thread_enable` | `query` | `boolean` | No | Включена ли функция смены режима бабл_тред |
| `change_bubble_thread_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `change_bubble_thread_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |

### `PUT` `/profile/settings/mobile/chat/file`
**Operation ID**: `3dc1f95b5056746ec5645bb7ec70607d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `multithreaded_upload` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/mobile/chat/list/view`
**Operation ID**: `9724948c16cb6bc3d8a65c14cd3715f4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-View` | Yes | Вид отображения |

### `PUT` `/profile/settings/mobile/chat/message/view`
**Operation ID**: `b9c7e6d3bea93621e985202bf13abdbc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-Message-View` | No | Вид отображения |
| `narrow_feed` | `query` | `boolean` | No | Узкая лента |

### `PUT` `/profile/settings/mobile/chat/show_as_button`
**Operation ID**: `377268a6543baa2c51d93f57841852db`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PATCH` `/profile/settings/mobile/theme`
**Summary**: Установить настройки в блоке mobile.theme  
**Operation ID**: `be471b7a1680d5bc24e263b8e4fb6ec3`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `auto` | `body (multipart/form-data)` | `boolean` | No |  |
| `name` | `body (multipart/form-data)` |  | No |  |
| `mode` | `body (multipart/form-data)` |  | No |  |
| `custom_theme` | `body (multipart/form-data)` | `string` | No |  |
| `window_gradient` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/settings/navbar`
**Summary**: Установить настройку navbar  
**Operation ID**: `af628e4fe30df3916c5d1bcd619fd7ab`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `home_order` | `query` | `integer` | No |  |
| `personal_active` | `query` | `boolean` | No |  |
| `personal_order` | `query` | `integer` | No |  |
| `events_active` | `query` | `boolean` | No |  |
| `events_order` | `query` | `integer` | No |  |
| `contacts_active` | `query` | `boolean` | No |  |
| `contacts_order` | `query` | `integer` | No |  |
| `groups_active` | `query` | `boolean` | No |  |
| `groups_order` | `query` | `integer` | No |  |
| `channels_active` | `query` | `boolean` | No |  |
| `channels_order` | `query` | `integer` | No |  |
| `teams_active` | `query` | `boolean` | No |  |
| `teams_order` | `query` | `integer` | No |  |
| `integrations_active` | `query` | `boolean` | No |  |
| `integrations_order` | `query` | `integer` | No |  |
| `works_active` | `query` | `boolean` | No |  |
| `works_order` | `query` | `integer` | No |  |
| `calendar_active` | `query` | `boolean` | No |  |
| `calendar_order` | `query` | `integer` | No |  |
| `meets_active` | `query` | `boolean` | No |  |
| `meets_order` | `query` | `integer` | No |  |
| `superorg_active` | `query` | `boolean` | No |  |
| `superorg_order` | `query` | `integer` | No |  |
| `telegram_active` | `query` | `boolean` | No |  |
| `telegram_order` | `query` | `integer` | No |  |

### `PUT` `/profile/settings/notification/activity/counter_application`
**Summary**: Установить настройку notification.activity.counter_application  
**Operation ID**: `980bf44129a5ad71a1bdb6bdb930a1e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/activity/counter_reaction`
**Summary**: Установить настройку notification.activity.counter_reaction  
**Operation ID**: `a1723e2a28a60224d64769f66ffdfcfa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/activity/counter_thread`
**Summary**: Установить настройку notification.activity.counter_thread  
**Operation ID**: `3b943cd04fe19cfcf639834b1723da9a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/chat`
**Summary**: Установить настройку notification.chat  
**Operation ID**: `0923a88a789a4601573e27e93445aae9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preview` | `query` | `boolean` | No |  |
| `is_sound_disabled` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/chat/sound`
**Operation ID**: `bf5620e5e2e63f2ef9a57a5cbe5fd24f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sound` | `query` | `Ref: Types-Chat-Notification-Sound` | Yes | Наименование звука |

### `PATCH` `/profile/settings/notification/counters`
**Operation ID**: `ff917060174cc00e277a842103e4e9c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `personal` | `body (multipart/form-data)` | `boolean` | No |  |
| `channels` | `body (multipart/form-data)` | `boolean` | No |  |
| `projects` | `body (multipart/form-data)` | `boolean` | No |  |
| `events` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/critical_in_silence`
**Summary**: Установить настройку notification.critical_in_silence  
**Operation ID**: `7c9d771d63730d3b4da99e8f018acbd3`  

Критические сообщения пробивают тишину (DND), если включено.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | Yes |  |

### `PUT` `/profile/settings/notification/is_desktop`
**Summary**: Установить настройку notification.is_desktop  
**Operation ID**: `ad56b369f86be19711293e4c15505985`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/is_mobile`
**Summary**: Установить настройку notification.is_mobile  
**Operation ID**: `e0bb84a3c062e5282cbacf267a357a5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/only`
**Summary**: Установить настройку notification.only  
**Operation ID**: `e64bb7a580e85b13145853fa53d704ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-Profile-Settings-Notification-Only` | Yes |  |

### `PUT` `/profile/settings/notification/outcoming_sound`
**Summary**: Установить настройку notification.outcoming_sound  
**Operation ID**: `9063a327a2f316e533476ed4e9e57b80`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/notification/work/counter`
**Summary**: Установить настройку notification.work.counter  
**Operation ID**: `506ae27b499b3c0c2ed42b4f0e9347f0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PATCH` `/profile/settings/privacy_settings`
**Summary**: Установить настройки privacy_settings  
**Operation ID**: `494e552b4cbcf62ac47cd6bf61ad495d`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_can_call_you` | `body (multipart/form-data)` |  | No |  |
| `who_see_location` | `body (multipart/form-data)` |  | No |  |
| `who_can_dm` | `body (multipart/form-data)` |  | No |  |
| `who_see_phone` | `body (multipart/form-data)` |  | No |  |
| `who_see_birthday` | `body (multipart/form-data)` |  | No |  |
| `who_see_email` | `body (multipart/form-data)` |  | No |  |
| `publish_game_activity` | `body (multipart/form-data)` | `boolean` | No | Публиковать игровую активность |

### `PUT` `/profile/settings/private/sort`
**Summary**: Изменение сортировки личной страницы  
**Operation ID**: `5a75a21bd2ee0a88d0e4d294562d07c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Private-Sort` | Yes | Значение |

### `PUT` `/profile/settings/red_dot`
**Summary**: Установить настройку red_dot  
**Operation ID**: `34cbb6253344e681fb0187a63c8e8815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/show`
**Operation ID**: `e3b07ddc57a365b092d41e962123e486`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Show` | Yes |  |

### `PATCH` `/profile/settings/sidebar`
**Operation ID**: `41265efedfe94d909a7c2f232c7de584`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `unread` | `body (multipart/form-data)` | `boolean` | No |  |
| `unread_count` | `body (multipart/form-data)` | `boolean` | No |  |
| `draft` | `body (multipart/form-data)` | `boolean` | No |  |
| `thread` | `body (multipart/form-data)` | `boolean` | No |  |
| `thread_count` | `body (multipart/form-data)` | `boolean` | No |  |
| `archive` | `body (multipart/form-data)` | `boolean` | No |  |
| `active_thread` | `body (multipart/form-data)` | `boolean` | No |  |
| `pin_system_folders` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/settings/sidebar` *(DEPRECATED)*
**Summary**: Установить настройку sidebar  
**Operation ID**: `e75f0b8838babe909b6628b7139c2626`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `unread` | `query` | `boolean` | No |  |
| `unread_count` | `query` | `boolean` | No |  |
| `draft` | `query` | `boolean` | No |  |
| `thread` | `query` | `boolean` | No |  |
| `thread_count` | `query` | `boolean` | No |  |
| `archive` | `query` | `boolean` | No |  |
| `active_thread` | `query` | `boolean` | No |  |
| `pin_system_folders` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/sort`
**Operation ID**: `2dcfce3090d4cb92e111fedc33c2eb79`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Sort` | Yes |  |

### `PUT` `/profile/settings/sound_scheme`
**Operation ID**: `84184152a83c010dbccdd9e99132b8ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-SoundScheme` | Yes |  |

### `PUT` `/profile/settings/theme/auto` *(DEPRECATED)*
**Summary**: Установить настройку theme.auto  
**Operation ID**: `448bca187c439c8d185708d0856ff02f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | Yes |  |

### `PUT` `/profile/settings/theme/mode` *(DEPRECATED)*
**Summary**: Установить настройку theme.mode  
**Operation ID**: `65582f4c07217338ae6412590e9432dd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `mode` | `query` | `Ref: Types-Theme-Mode` | Yes | Модификация |

### `PUT` `/profile/settings/theme/name` *(DEPRECATED)*
**Summary**: Установить настройку theme.name  
**Operation ID**: `92c82d59b6d67afc7a70a9bdf346620e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `name` | `query` | `Ref: Types-Theme-Name` | Yes | Наименование темы |

### `PATCH` `/profile/settings/voice_video`
**Summary**: Установить настройки voice_video  
**Operation ID**: `3e5ff4c7b8de7e6101dfb1a4dc1e33fd`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel[auto_connect]` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_mode` | `body (multipart/form-data)` |  | No |  |
| `input_sound_activation` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_sound_deactivation` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_hot_key` | `body (multipart/form-data)` | `string` | No |  |
| `audio_noise_reduction` | `body (multipart/form-data)` |  | No |  |
| `audio_auto_sound_control` | `body (multipart/form-data)` | `boolean` | No |  |
| `camera_preview` | `body (multipart/form-data)` | `boolean` | No |  |
| `screen_cast_auto_view` | `body (multipart/form-data)` | `boolean` | No |  |
| `voice_room_auto_connect` | `body (multipart/form-data)` | `boolean` | No |  |
| `voice_room_micro_mute` | `body (multipart/form-data)` | `boolean` | No |  |
| `call_pin_member` | `body (multipart/form-data)` | `boolean` | No |  |
| `call_bg_card` | `body (multipart/form-data)` |  | No |  |
| `call_sound_exit` | `body (multipart/form-data)` | `boolean` | No |  |
| `p2p_end_if_one_member` | `body (multipart/form-data)` | `boolean` | No |  |
| `pip_mode` | `body (multipart/form-data)` |  | No |  |
| `call_ui_auto_hide` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/settings/voice_video/channel/auto_connect` *(DEPRECATED)*
**Summary**: Установить настройку voice_video.channel.auto_connect  
**Operation ID**: `8d92eccd8160c6635c3d361f097e672e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `DELETE` `/profile/settings/wallpaper`
**Summary**: Снять обои (файл и пресет)  
**Operation ID**: `6a16e2989cff54d9da868b3fb0649261`  

Снимает активный файл и сбрасывает пресет. Файл остаётся в таблице до сбора мусора

### `POST` `/profile/settings/wallpaper`
**Summary**: Применить файл обоев  
**Operation ID**: `570a8f0de7c919a25700933a639cb7ba`  

Применяет загруженный файл обоев. Файл должен принадлежать текущему пользователю

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/profile/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев  
**Operation ID**: `fed2522b019b6bb13cdf4d3b3c7518ad`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PUT` `/profile/settings/web/chat/file`
**Operation ID**: `9291712bd5eefcb3ba66a3b6930fc7c1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `multithreaded_upload` | `query` | `boolean` | No |  |

### `PUT` `/profile/settings/web/chat/list/settings`
**Operation ID**: `f196f07cf5fdeb2652231fed10005d54`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-Settings-View` | Yes | Вид отображения |

### `PUT` `/profile/settings/web/chat/list/view`
**Operation ID**: `d9377bd756c06ad1475c28898a1f1b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-View` | Yes | Вид отображения |

### `PUT` `/profile/settings/web/chat/message/view`
**Operation ID**: `dcbe82f8779f6d3807cb9a74b791dd02`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-Message-View` | No | Вид отображения |
| `narrow_feed` | `query` | `boolean` | No | Узкая лента |

### `PUT` `/profile/settings/web/chat/show_as_button`
**Operation ID**: `b8c70435e37354f3d47be321121d5503`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `PATCH` `/profile/settings/web/theme`
**Summary**: Установить настройки в блоке web.theme  
**Operation ID**: `1ea675d7666b796c594d37e620879d5c`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `auto` | `body (multipart/form-data)` | `boolean` | No |  |
| `name` | `body (multipart/form-data)` |  | No |  |
| `mode` | `body (multipart/form-data)` |  | No |  |
| `contrast_mode` | `body (multipart/form-data)` | `boolean` | No |  |
| `darker_sidebar` | `body (multipart/form-data)` | `boolean` | No |  |
| `custom_theme` | `body (multipart/form-data)` | `string` | No |  |
| `window_gradient` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/time12hour`
**Summary**: Установить время формата 12 часов  
**Operation ID**: `1669805803f3ba71640cd126f8f5d4ce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No | Формат 12 часов |

### `PUT` `/profile/timezone`
**Summary**: Установить таймзону  
**Operation ID**: `2c9b7e9cb9ba4137531bdaf6eb8ba3f7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Example Europe/Moscow |

### `PUT` `/profile/timezone/manual`
**Summary**: Установить таймзону вручную  
**Operation ID**: `14a205b70bd66b2892e0879fbed629e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |

### `GET` `/profile/valid/email`
**Summary**: Запрос кода подтверждения почты  
**Operation ID**: `bf2e2b33ec95a82518a3679d38d54f25`  

### `POST` `/profile/valid/email`
**Summary**: Ввод кода подтверждения почты  
**Operation ID**: `d732f07007172a6ce31ad3cd2969704e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `query` | `string` | Yes |  |

### `GET` `/profile/valid/phone`
**Summary**: Запрос кода подтверждения телефона  
**Operation ID**: `208ffa6971e85419600b7e129d52db83`  

### `POST` `/profile/valid/phone`
**Summary**: Ввод кода подтверждения телефона  
**Operation ID**: `9fff5f7c6e252ef13092d62a447c347f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `query` | `string` | Yes |  |

### `PUT` `/profile/write/who_can` *(DEPRECATED)*
**Summary**: Настройка кто может вам писать  
**Operation ID**: `1ca2f0141f5f5f94104a836450aa003d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who` | `query` | `Ref: Types-User-Who-Can-Write-You` | Yes |  |

---

<a id="tag-profile-settings"></a>
## Tag: Profile_Settings

### `PATCH` `/profile/settings/advanced`
**Summary**: Установить настройку advanced  
**Operation ID**: `08b6fa4cc1dd64ad89dacc4227b1bae2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show_avatar_channel` | `query` | `boolean` | No |  |
| `show_avatar_private_chat` | `query` | `boolean` | No |  |
| `display_chat_mention_list_up` | `query` | `boolean` | No |  |
| `display_chat_muted_list_up` | `query` | `boolean` | No |  |
| `post_private_chat_online_section_up` | `query` | `boolean` | No |  |
| `post_external_private_chat_other_section` | `query` | `boolean` | No |  |
| `separate_section_opened_closed_channel` | `query` | `boolean` | No |  |
| `send_message_by_enter` | `query` | `boolean` | No |  |
| `offline_indicator` | `query` | `boolean` | No |  |
| `voice_transcription` | `query` | `boolean` | No |  |
| `link_preview` | `query` | `boolean` | No |  |
| `collapse_long_messages` | `query` | `boolean` | No |  |
| `show_idle_status` | `query` | `boolean` | No | Показывать статус «Отошёл» |

### `PUT` `/profile/settings/advanced` *(DEPRECATED)*
**Summary**: Установить настройку advanced  
**Operation ID**: `3d7985c9b5e4a0e5876f4525f95ae896`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show_avatar_channel` | `query` | `boolean` | No |  |
| `show_avatar_private_chat` | `query` | `boolean` | No |  |
| `display_chat_mention_list_up` | `query` | `boolean` | No |  |
| `display_chat_muted_list_up` | `query` | `boolean` | No |  |
| `post_private_chat_online_section_up` | `query` | `boolean` | No |  |
| `post_external_private_chat_other_section` | `query` | `boolean` | No |  |
| `separate_section_opened_closed_channel` | `query` | `boolean` | No |  |
| `send_message_by_enter` | `query` | `boolean` | No |  |
| `offline_indicator` | `query` | `boolean` | No |  |

### `PATCH` `/profile/settings/hotkeys`
**Summary**: Установить настройку hotkeys  
**Operation ID**: `ab584f08e8d63013a947cc0f670c5ee5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `call_micro_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения микрофона |
| `call_micro_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_micro_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_sound_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения звука |
| `call_sound_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_sound_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_video_enable` | `query` | `boolean` | No | Включена ли функция включения/выключения видео |
| `call_video_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_video_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `call_end_enable` | `query` | `boolean` | No | Включена ли функция покидания звонка |
| `call_end_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `call_end_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `search_enable` | `query` | `boolean` | No | Включена ли функция открытия поиска |
| `search_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `search_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `change_lang_enable` | `query` | `boolean` | No | Включена ли функция смены языка |
| `change_lang_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `change_lang_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |
| `change_bubble_thread_enable` | `query` | `boolean` | No | Включена ли функция смены режима бабл_тред |
| `change_bubble_thread_key_mac` | `query` | `string` | No | Клавиша для Mac |
| `change_bubble_thread_key_win` | `query` | `string` | No | Клавиша для Windows/Linux |

### `PATCH` `/profile/settings/mobile/theme`
**Summary**: Установить настройки в блоке mobile.theme  
**Operation ID**: `be471b7a1680d5bc24e263b8e4fb6ec3`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `auto` | `body (multipart/form-data)` | `boolean` | No |  |
| `name` | `body (multipart/form-data)` |  | No |  |
| `mode` | `body (multipart/form-data)` |  | No |  |
| `custom_theme` | `body (multipart/form-data)` | `string` | No |  |
| `window_gradient` | `body (multipart/form-data)` | `boolean` | No |  |

### `PUT` `/profile/settings/navbar`
**Summary**: Установить настройку navbar  
**Operation ID**: `af628e4fe30df3916c5d1bcd619fd7ab`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `home_order` | `query` | `integer` | No |  |
| `personal_active` | `query` | `boolean` | No |  |
| `personal_order` | `query` | `integer` | No |  |
| `events_active` | `query` | `boolean` | No |  |
| `events_order` | `query` | `integer` | No |  |
| `contacts_active` | `query` | `boolean` | No |  |
| `contacts_order` | `query` | `integer` | No |  |
| `groups_active` | `query` | `boolean` | No |  |
| `groups_order` | `query` | `integer` | No |  |
| `channels_active` | `query` | `boolean` | No |  |
| `channels_order` | `query` | `integer` | No |  |
| `teams_active` | `query` | `boolean` | No |  |
| `teams_order` | `query` | `integer` | No |  |
| `integrations_active` | `query` | `boolean` | No |  |
| `integrations_order` | `query` | `integer` | No |  |
| `works_active` | `query` | `boolean` | No |  |
| `works_order` | `query` | `integer` | No |  |
| `calendar_active` | `query` | `boolean` | No |  |
| `calendar_order` | `query` | `integer` | No |  |
| `meets_active` | `query` | `boolean` | No |  |
| `meets_order` | `query` | `integer` | No |  |
| `superorg_active` | `query` | `boolean` | No |  |
| `superorg_order` | `query` | `integer` | No |  |
| `telegram_active` | `query` | `boolean` | No |  |
| `telegram_order` | `query` | `integer` | No |  |

### `PATCH` `/profile/settings/notification/counters`
**Operation ID**: `ff917060174cc00e277a842103e4e9c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `personal` | `body (multipart/form-data)` | `boolean` | No |  |
| `channels` | `body (multipart/form-data)` | `boolean` | No |  |
| `projects` | `body (multipart/form-data)` | `boolean` | No |  |
| `events` | `body (multipart/form-data)` | `boolean` | No |  |

### `PATCH` `/profile/settings/privacy_settings`
**Summary**: Установить настройки privacy_settings  
**Operation ID**: `494e552b4cbcf62ac47cd6bf61ad495d`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_can_call_you` | `body (multipart/form-data)` |  | No |  |
| `who_see_location` | `body (multipart/form-data)` |  | No |  |
| `who_can_dm` | `body (multipart/form-data)` |  | No |  |
| `who_see_phone` | `body (multipart/form-data)` |  | No |  |
| `who_see_birthday` | `body (multipart/form-data)` |  | No |  |
| `who_see_email` | `body (multipart/form-data)` |  | No |  |
| `publish_game_activity` | `body (multipart/form-data)` | `boolean` | No | Публиковать игровую активность |

### `PATCH` `/profile/settings/sidebar`
**Operation ID**: `41265efedfe94d909a7c2f232c7de584`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `unread` | `body (multipart/form-data)` | `boolean` | No |  |
| `unread_count` | `body (multipart/form-data)` | `boolean` | No |  |
| `draft` | `body (multipart/form-data)` | `boolean` | No |  |
| `thread` | `body (multipart/form-data)` | `boolean` | No |  |
| `thread_count` | `body (multipart/form-data)` | `boolean` | No |  |
| `archive` | `body (multipart/form-data)` | `boolean` | No |  |
| `active_thread` | `body (multipart/form-data)` | `boolean` | No |  |
| `pin_system_folders` | `body (multipart/form-data)` | `boolean` | No |  |

### `PATCH` `/profile/settings/voice_video`
**Summary**: Установить настройки voice_video  
**Operation ID**: `3e5ff4c7b8de7e6101dfb1a4dc1e33fd`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel[auto_connect]` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_mode` | `body (multipart/form-data)` |  | No |  |
| `input_sound_activation` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_sound_deactivation` | `body (multipart/form-data)` | `boolean` | No |  |
| `input_hot_key` | `body (multipart/form-data)` | `string` | No |  |
| `audio_noise_reduction` | `body (multipart/form-data)` |  | No |  |
| `audio_auto_sound_control` | `body (multipart/form-data)` | `boolean` | No |  |
| `camera_preview` | `body (multipart/form-data)` | `boolean` | No |  |
| `screen_cast_auto_view` | `body (multipart/form-data)` | `boolean` | No |  |
| `voice_room_auto_connect` | `body (multipart/form-data)` | `boolean` | No |  |
| `voice_room_micro_mute` | `body (multipart/form-data)` | `boolean` | No |  |
| `call_pin_member` | `body (multipart/form-data)` | `boolean` | No |  |
| `call_bg_card` | `body (multipart/form-data)` |  | No |  |
| `call_sound_exit` | `body (multipart/form-data)` | `boolean` | No |  |
| `p2p_end_if_one_member` | `body (multipart/form-data)` | `boolean` | No |  |
| `pip_mode` | `body (multipart/form-data)` |  | No |  |
| `call_ui_auto_hide` | `body (multipart/form-data)` | `boolean` | No |  |

### `DELETE` `/profile/settings/wallpaper`
**Summary**: Снять обои (файл и пресет)  
**Operation ID**: `6a16e2989cff54d9da868b3fb0649261`  

Снимает активный файл и сбрасывает пресет. Файл остаётся в таблице до сбора мусора

### `POST` `/profile/settings/wallpaper`
**Summary**: Применить файл обоев  
**Operation ID**: `570a8f0de7c919a25700933a639cb7ba`  

Применяет загруженный файл обоев. Файл должен принадлежать текущему пользователю

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `wallpaper_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор файла из ответа загрузочного хука |

### `PATCH` `/profile/settings/wallpaper/display`
**Summary**: Установить параметры отображения обоев  
**Operation ID**: `fed2522b019b6bb13cdf4d3b3c7518ad`  

Если параметр не предавать он будет пропущен. Значение preset не пустой строки снимает активный файл: пресет и файл взаимоисключающи

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preset` | `body (multipart/form-data)` | `string` | No | Название пресета из ассетов клиента; пустая строка — сброс пресета |
| `opacity_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, светлая тема |
| `opacity_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность обоев, тёмная тема |
| `opacity_bubble_light` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, светлая тема |
| `opacity_bubble_dark` | `body (multipart/form-data)` | `integer` | No | Прозрачность пузырей сообщений, тёмная тема |
| `blur_light` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, светлая тема |
| `blur_dark` | `body (multipart/form-data)` | `integer` | No | Размытие обоев, тёмная тема |
| `contrast_light` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, светлая тема |
| `contrast_dark` | `body (multipart/form-data)` | `integer` | No | Контраст обоев, тёмная тема |
| `luminance` | `body (multipart/form-data)` | `integer` | No | Яркость обоев |

### `PATCH` `/profile/settings/web/theme`
**Summary**: Установить настройки в блоке web.theme  
**Operation ID**: `1ea675d7666b796c594d37e620879d5c`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `auto` | `body (multipart/form-data)` | `boolean` | No |  |
| `name` | `body (multipart/form-data)` |  | No |  |
| `mode` | `body (multipart/form-data)` |  | No |  |
| `contrast_mode` | `body (multipart/form-data)` | `boolean` | No |  |
| `darker_sidebar` | `body (multipart/form-data)` | `boolean` | No |  |
| `custom_theme` | `body (multipart/form-data)` | `string` | No |  |
| `window_gradient` | `body (multipart/form-data)` | `boolean` | No |  |

---

<a id="tag-publicapi"></a>
## Tag: PublicApi

### `POST` `/public-api/tokens`
**Operation ID**: `a8d7603b31bfdd3662c4d944d61bc878`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `body (multipart/form-data)` | `string` | Yes |  |
| `scopes` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `GET` `/public/v1/activity/export`
**Summary**: Выгрузка активности компании в CSV  
**Operation ID**: `30822604c72b44b24f1bca9772e5f95c`  

Выгрузка активности пользователей компании за период: CSV (RFC 4180, запятая, UTF-8 с BOM), колонки — как в разделе «Активность»: 13 исторических колонок (позиции неизменны) плюс в конце Office, Division, JobTitle, Email и Manager (руководитель — `lenza_id` учётки). Пустой период — окно по умолчанию (14 дней). Окно счёта ограничено 14 днями. С `include_all=1` в выгрузку попадают все учётки компании, включая без активности в окне; без него — только учётки, у которых `last_online` внутри периода, поэтому для сверки штата целиком нужен `include_all=1`. Упразднённые учётки не выгружаются. Строки упорядочены по `ID` учётки, порядок одинаков между выгрузками. Связывать выгрузку со своей системой надо по `ID`, а не по почте: почта в каталоге клиента может повторяться. Ошибки всегда возвращаются JSON-ом (envelope 6.1).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date_start` | `query` | `string` | No | Начало периода, `Y-m-d` (включительно) |
| `date_end` | `query` | `string` | No | Конец периода, `Y-m-d` (включительно) |
| `include_all` | `query` | `boolean` | No | 1 — включить все учётки компании, включая без активности в периоде |

### `POST` `/public/v1/bots/channels`
**Summary**: Создать канал или группу  
**Operation ID**: `deb608de9f67bb5b9d9d5e015921cbc0`  

Создаёт канал или группу: владелец бота (создатель интеграции) — владелец чата, бот — администратор. Чат создаётся в компании владельца и с его правами (настройка компании «кто создаёт каналы»). По умолчанию создаётся закрытая группа (`type: group`), `type: channel` — публичный канал, он появляется у всех сотрудников компании. Если у веб-хука выключен флаг «Добавлять владельца в созданный чат» (`add_owner_to_chat = false`), владелец после создания выходит из чата, а владельцем (`owner_id`) становится бот. Тело — JSON: `title` (обязательно, до 255 символов), `type` (`group` по умолчанию или `channel`), `description` (до 1000), `avatar_id` (из загрузчика `POST /public/v1/bots/channels/avatar/upload-link`), `publication` и `security` — настройки публикаций и безопасности (опционально). 403 `owner_unavailable` — владелец бота не активен в компании; 403 `owner_cannot_create_channel` — владельцу запрещено создавать каналы; 403 `bot_blocked` — бот заблокирован в компании.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (application/json)` | `string` | Yes | Название (непустое, до 255 символов) |
| `description` | `body (application/json)` | `string` | No | Описание (до 1000 символов) |
| `avatar_id` | `body (application/json)` | `string` | No | Id аватара, загруженного ботом через POST /public/v1/bots/channels/avatar/upload-link |
| `type` | `body (application/json)` | `string` | No | Тип чата: `group` — закрытая группа (по умолчанию) или `channel` — публичный канал, он появляется у всех сотрудников компании |
| `publication` | `body (application/json)` | `object` | No | Настройки публикаций канала |
| `security` | `body (application/json)` | `object` | No | Настройки безопасности канала |

### `POST` `/public/v1/bots/channels/avatar/upload-link`
**Summary**: Ссылка для загрузки аватара канала  
**Operation ID**: `cb79c9cd7116b75582f2780e6f523a58`  

Одноразовая ссылка загрузчика аватара канала. Загрузите изображение на `url` (multipart, поле `file`): загрузчик ответит `{"response": {"id": "..."}}`. Этот `id` передайте как `avatar_id` в `POST /public/v1/bots/channels` или `PATCH /public/v1/bots/channels/{channel_id}`.

### `PATCH` `/public/v1/bots/channels/{channel_id}`
**Summary**: Изменить канал  
**Operation ID**: `ab45779d3cae4d02c2d39d6546a49ad1`  

`channel_id` — hash канала (uuid). Бот должен быть администратором канала (иначе 403 `bot_not_admin`; канал, где бота нет, — 404). Управляются каналы и группы компании (иначе 403 `unsupported_chat_type`). Тело — JSON, все поля опциональные (нужно хотя бы одно): `title`, `description`, `avatar_id` (null — убрать аватар), `type` (`channel` | `group`), `publication`, `security` (передаются только меняемые настройки). Ответ — канал после изменений.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `title` | `body (application/json)` | `string` | No | Название (непустое, до 255 символов) |
| `description` | `body (application/json)` | `string` | No | Описание (до 1000 символов; пустая строка — очистить) |
| `avatar_id` | `body (application/json)` | `string` | No | Id аватара, загруженного ботом через POST /public/v1/bots/channels/avatar/upload-link; null — убрать аватар |
| `type` | `body (application/json)` | `string` | No | Тип: channel — публичный канал (виден всей компании), group — приватный (только участники) |
| `publication` | `body (application/json)` | `object` | No | Настройки публикаций канала |
| `security` | `body (application/json)` | `object` | No | Настройки безопасности канала |

### `POST` `/public/v1/bots/channels/{channel_id}/members`
**Summary**: Добавить участников канала  
**Operation ID**: `ccd6906e4640781f73a2201b2c890f70`  

Добавляет пользователей в канал. Бот должен быть администратором канала. Тело — JSON `{"user_ids": ["..."]}`: hash пользователей (до 100), только активные пользователи компании канала (иначе 400 с `details.invalid`). Ответ раскладывает каждый hash в `added`, `already_members` или `skipped` (не добавлен по правилам чата).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `user_ids` | `body (application/json)` | Array of `string` | Yes | Hash пользователей (uuid), до 100; только активные пользователи компании канала |

### `DELETE` `/public/v1/bots/channels/{channel_id}/members/{user_id}`
**Summary**: Удалить участника канала  
**Operation ID**: `99e41086b8c388b9ca747befe39a62c8`  

Удаляет участника из канала. Бот должен быть администратором канала. Не участник — 404; владелец канала, сам бот, другой бот — 403 (`cannot_manage_owner`, `cannot_manage_self`, `cannot_manage_bot`).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `user_id` | `path` | `string` | Yes | Hash участника (uuid) |

### `PATCH` `/public/v1/bots/channels/{channel_id}/members/{user_id}`
**Summary**: Сменить роль участника канала  
**Operation ID**: `5bd2c74d1f144acee974fb72acf01dd5`  

Меняет роль участника. Тело — JSON `{"role": "admin" | "member"}`. Бот должен быть администратором канала. Не участник — 404; владелец канала, сам бот, другой бот — 403 (`cannot_manage_owner`, `cannot_manage_self`, `cannot_manage_bot`). Повтор той же роли — успех без изменений.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `user_id` | `path` | `string` | Yes | Hash участника (uuid) |
| `role` | `body (application/json)` | `string` | Yes | Роль: admin — администратор, member — участник |

### `POST` `/public/v1/bots/channels/{channel_id}/teams`
**Summary**: Подключить команду к каналу  
**Operation ID**: `f2596989da219c3e9ff468d038825bf9`  

Подключает команду к каналу: её участники добавляются в канал и дальше следуют за составом команды. Тело — JSON `{"team_id": "..."}`. Бот должен быть администратором канала. Доступны открытые команды компании канала (private и общая команда компании — 404). Уже подключённая команда — успех без изменений.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `team_id` | `body (application/json)` | `string` | Yes | Id команды (uuid): открытая команда компании канала |

### `DELETE` `/public/v1/bots/channels/{channel_id}/teams/{team_id}`
**Summary**: Отключить команду от канала  
**Operation ID**: `2f8a8e924d25dc666eefd90ef74d63cb`  

Отключает команду от канала: участники, попавшие в канал только через команду, выходят из него, добавленные вручную остаются. Бот должен быть администратором канала. Команда не подключена или недоступна — 404.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `channel_id` | `path` | `string` | Yes | Hash канала (uuid) |
| `team_id` | `path` | `string` | Yes | Id команды (uuid) |

### `GET` `/public/v1/bots/chats`
**Summary**: Чаты, куда добавлен бот  
**Operation ID**: `b1c036c8d2cf8e3fcd647e7c7c6cf582`  

Сабъекты, где бот-пользователь интеграции состоит в чате (in_chat). Cursor-пагинация: `?limit=` (1–200, дефолт 50) и `?cursor=` (из `next_cursor`). Сортировка — по дате создания чата (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `POST` `/public/v1/bots/chats/{chat_hash}/files/upload-link`
**Summary**: Ссылка для загрузки файла  
**Operation ID**: `0f2ac5fc9e949891a714e21cf4d863e7`  

Одноразовая ссылка загрузчика файлов (срок действия — по настройкам storage). Чат должен существовать, и бот должен быть в нём (иначе 404). Доступна только при `allow_attachment` интеграции; иначе 403 attachments_not_allowed.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_hash` | `path` | `string` | Yes | Hash чата (uuid) |

### `POST` `/public/v1/bots/chats/{chat_hash}/messages`
**Summary**: Отправить сообщение от имени бота  
**Operation ID**: `b38023536d52309dfd3bbb71346931d1`  

`chat_hash` — hash чата (uuid), куда добавлен бот. Тело — JSON `{"content": "...", "reply_id": "...", "priority": "..."}: `content` (непустое, до 4000 символов), `reply_id` — hash родительского сообщения (ответ), опционально, `priority` — normal (по умолчанию) | low (без звука), опционально. Сообщение атрибутируется бот-пользователю интеграции.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_hash` | `path` | `string` | Yes | Hash чата (uuid) |
| `content` | `body (application/json)` | `string` | Yes | Текст сообщения (непустое, до 4000 символов) |
| `reply_id` | `body (application/json)` | `string` | No | Hash родительского сообщения (ответ в тред), опционально |
| `priority` | `body (application/json)` | `string` | No | Приоритет сообщения: normal (по умолчанию) \| low — без звука (доставка и пуш без звука). critical в этом методе недоступен |

### `GET` `/public/v1/bots/commands`
**Summary**: Список /команд бота  
**Operation ID**: `0e3704249dc48de4e6f39d8826edbcd2`  

Реестр /команд бота (`integration.external_commands`). Вызов команды пользователем в чате приходит боту событием `message.created` с `payload.message.content`, начинающимся с префикса команды. Непустой реестр ограничивает доставку: бот получает только сообщения, начинающиеся с одной из команд, остальная переписка события не создаёт. Пустой реестр — доставляются все сообщения чатов с ботом.

### `PATCH` `/public/v1/bots/commands`
**Summary**: Обновить /команды бота  
**Operation ID**: `e86bc97d0bd875f3bd316b08b0e6c941`  

Замещает список /команд бота целиком: `{"commands": ["/start", ...]}`. Формат команды — `/` + lowercase-буквы (до 32 символов). Непустой список ограничивает доставку только сообщениями, начинающимися с команды; пустой массив — фильтрации нет, доставляются все сообщения чатов с ботом. Невалидная команда — 400 validation_failed.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `commands` | `body (application/json)` | Array of `string` | Yes | Новый список команд (строки вида `/start`); пустой массив — отключить все команды |

### `GET` `/public/v1/bots/events`
**Summary**: События внешней истории бота  
**Operation ID**: `d3ad0d9cfd4310d58237c072a7fee250`  

Очередь событий интеграции (внешняя история). Пуллинг (Q-10a): события хранятся до ack (at-least-once, Q-8). Cursor-пагинация: `?limit=` (1–100, дефолт 50) и `?cursor=` (из `next_cursor`). Сортировка — по времени создания события (ASC). Для ack события используйте `POST /public/v1/bots/events/ack`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Размер страницы (1–100; значения выше завышаются до 100, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `POST` `/public/v1/bots/events/ack`
**Summary**: Подтвердить событие (ack)  
**Operation ID**: `1226dac0b0b000c7b1735aa626e4fc01`  

Удаляет событие из очереди внешней истории этой интеграции — событие больше не возвращается при пуллинге. Идентификатор — `event_id` (hash события из `GET /public/v1/bots/events`). Чужое/неизвестное событие — 404 not_found. Повторный ack уже удалённого события — также 404 (идемпотентность: повтор не меняет состояние).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `event_id` | `body (application/json)` | `string` | Yes | Hash события (uuid) — идентификатор для ack |

### `GET` `/public/v1/bots/profile`
**Summary**: Профиль бота  
**Operation ID**: `bc45aa32bbbe1a9e1c756ad2e80356b4`  

Метаданные бота: название, описание, аватар (от привязанного пользователя), внешний URL, настройки загрузок и внешней истории. Требует бот-токен (интеграция).

### `PATCH` `/public/v1/bots/profile`
**Summary**: Изменить профиль бота  
**Operation ID**: `b2ace9a1bc3b1d956ebb05d34f674096`  

Тело — JSON, все поля опциональные: `title` (непустое, до 255 символов), `description` (до 1000 символов), `external_url` (http/https URL, до 500 символов), `external_history_enabled` (bool), `add_owner_to_chat` (bool). Ответ — обновлённый профиль.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (application/json)` | `string` | No | Название бота (непустое, до 255 символов) |
| `description` | `body (application/json)` | `string` | No | Описание (до 1000 символов) |
| `external_url` | `body (application/json)` | `string` | No | Внешний URL (http/https, до 500 символов) |
| `external_history_enabled` | `body (application/json)` | `boolean` | No | Ведение внешней истории сообщений |
| `add_owner_to_chat` | `body (application/json)` | `boolean` | No | Добавление владельца в созданный ботом чат |

### `GET` `/public/v1/channels`
**Summary**: Список каналов компании  
**Operation ID**: `330a858cf20b780ed091794a91032578`  

Каналы — сабъекты типа channel/channel_public, не в архиве. Cursor-пагинация: `?limit=` (1–200, дефолт 50) и `?cursor=` (из `next_cursor` предыдущей страницы). Сортировка — по дате создания (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `GET` `/public/v1/channels/{id}`
**Summary**: Метаданные канала  
**Operation ID**: `494baf93e8b6a31b512b37f46dfa8453`  

`id` — hash канала (uuid). Только каналы компании токена (channel/channel_public, не в архиве); чужие и архивные — 404 not_found.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes | Hash канала (uuid) |

### `POST` `/public/v1/channels/{id}/messages`
**Summary**: Отправить текстовое сообщение в канал  
**Operation ID**: `8f16d7a5f951158c29addb4c7aa0f228`  

`id` — hash канала (uuid). Тело — JSON `{"content": "..."}` (непустое, до 4000 символов), опционально `priority`: normal | low | critical (low — без звука; critical пробивает тишину у адресатов с включённой настройкой). Сообщение атрибутируется интеграции (bot-пользователь компании, имя = имя токена; инвариант 9). Файлы, вложения, треды, теги в v1 не поддерживаются.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes | Hash канала (uuid) |
| `content` | `body (application/json)` | `string` | Yes | Текст сообщения: непустой (после снятия обрамляющих пробелов), до 4000 символов |
| `priority` | `body (application/json)` | `string` | No | Приоритет сообщения: normal (по умолчанию) \| low — без звука (доставка и пуш без звука) \| critical. Критическое пробивает тишину у адресатов с включённой настройкой «критические — даже в тишине». |

### `GET` `/public/v1/telegram/access-history`
**Summary**: История привязок Telegram за период  
**Operation ID**: `75452d15246dfb9d259b8712369440f6`  

Кто и когда подключил Telegram в компании: telegram id, hash сотрудника-владельца, id аккаунта моста, момент привязки. Период — unix-секунды, включительно. Отключения в истории не отражены (hard-DELETE без журнала), `action` всегда `added`. Cursor-пагинация: `?limit=` (1–200, дефолт 50), `?cursor=`; сортировка — по моменту привязки (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `from` | `query` | `integer` | No | Начало периода, unix-секунды (включительно) |
| `to` | `query` | `integer` | No | Конец периода, unix-секунды (включительно) |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `GET` `/public/v1/telegram/accounts`
**Summary**: Привязки Telegram сотрудников компании  
**Operation ID**: `c3cc8cf13b069b24a478b9846f56dec4`  

Сотрудники компании, подключившие Telegram через QR: внешний id телеграм-аккаунта, hash сотрудника-владельца, id аккаунта моста, дата привязки и статус сотрудника. Незавершённые привязки (QR не отсканирован) не отдаются. Cursor-пагинация: `?limit=` (1–200, дефолт 50), `?cursor=`; сортировка — по дате привязки (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `GET` `/public/v1/telegram/messages`
**Summary**: Сообщения, отзеркаленные из Telegram  
**Operation ID**: `114388577990afb95466d85364c00118`  

Сообщения, отзеркаленные из Telegram в чаты компании: id сообщения в Lenza, внешние id сообщения и чата, отправитель (telegram id), текст, дата. Период — unix-секунды, включительно; фильтр `telegram_user_id` — по отправителю. Cursor-пагинация: `?limit=` (1–200, дефолт 50), `?cursor=`; сортировка — по времени сообщения (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `from` | `query` | `integer` | No | Начало периода, unix-секунды (включительно) |
| `to` | `query` | `integer` | No | Конец периода, unix-секунды (включительно) |
| `telegram_user_id` | `query` | `string` | No | Фильтр по отправителю: идентификатор пользователя Telegram |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

### `GET` `/public/v1/users`
**Summary**: Список пользователей компании  
**Operation ID**: `9d0597904e32c1875e07905afc756da3`  

Все неупразднённые пользователи компании (delete_at null), включая приглашённых. Без email/phone/city. Cursor-пагинация: `?limit=` (1–200, дефолт 50), `?cursor=`; сортировка — по id (ASC).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Размер страницы (максимум 200; значения выше завышаются до 200, не 400) |
| `cursor` | `query` | `string` | No | Курсор пагинации: непрозрачная base64url-строка из предыдущего ответа |

---

<a id="tag-push"></a>
## Tag: Push

### `DELETE` `/push/apns`
**Summary**: Удалить push токен устройства  
**Operation ID**: `2e317d808b62cde0cd2153593b85c8ee`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |
| `user_hash` | `body (multipart/form-data)` | `string` | No |  |
| `user_id` | `body (multipart/form-data)` | `string` | No |  |

### `POST` `/push/apns`
**Summary**: Установить push токен устройства  
**Operation ID**: `e40c17f002db2ca8d36e3308143859ca`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый apple |

### `DELETE` `/push/apns_voip`
**Summary**: Удалить push voip токен устройства  
**Operation ID**: `c7c89a236f91fba27a8113b212c413b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |
| `user_hash` | `body (multipart/form-data)` | `string` | No |  |
| `user_id` | `body (multipart/form-data)` | `string` | No |  |

### `POST` `/push/apns_voip`
**Summary**: Установить push voip токен устройства  
**Operation ID**: `4381338ace367b068522d7bc54703737`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый apple |

### `DELETE` `/push/fcm`
**Summary**: Удалить push токен устройства  
**Operation ID**: `210e67f47efb6ce9fc0be495e385a2ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `body (multipart/form-data)` | `string` | Yes |  |
| `user_hash` | `body (multipart/form-data)` | `string` | No |  |
| `user_id` | `body (multipart/form-data)` | `string` | No |  |

### `POST` `/push/fcm`
**Summary**: Установить push токен устройства  
**Operation ID**: `6f55e5c069164a033a4a7ded63cf17d1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый firebase |

---

<a id="tag-search"></a>
## Tag: Search

### `GET` `/search`
**Summary**: Глобальный поиск  
**Operation ID**: `7d7d18e0739b46fa1f2c42c01c244cc0`  

Глобальный поиск по сообщениям, тредам, файлам и контактам. Строка поиска ищется с учётом раскладки клавиатуры: набранное не в той раскладке находится в правильном написании.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | Yes | Строка поиска, минимум 3 символа |
| `offset` | `query` | `integer` | No | Смещение для пагинации. Не используется при type=ALL |
| `limit` | `query` | `integer` | No | Максимум записей в одном списке ответа, не более 50. Не используется при type=ALL (фиксированно по 5 записей каждой сущности) |
| `type` | `query` | `Ref: Types-Search-Type` | Yes | Что искать: * `ALL` — все сущности сразу: по 5 записей каждого вида, `offset`/`limit` игнорируются; * `MESSAGE` — сообщения чатов и ответы тредов одним общим списком, отсортированным по дате (у ответа треда `subject_type = thread`, `subject_hash` — хэш треда, `parent_subject_hash` — хэш родительского чата); * `THREAD` — **устарел**: возвращает только старые треды (legacy); ответы новых тредов ищите через `MESSAGE`; * `CONTACT` — контакты, поиск в том числе по дополнительным полям профиля; * `FILE` — файлы во всех чатах, где состоит пользователь, включая треды (голосовые сообщения и видеосообщения-кружки исключены); * `MESSAGE_OTHER` — не используется, список всегда пуст. |

### `GET` `/search/chat/{hash}`
**Summary**: Поиск по чату  
**Operation ID**: `a691ad3acde1934cc027cccfcdb57471`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `searchByThread` | `query` | `boolean` | No | Добавить в поиск треды |
| `s` | `query` | `string` | Yes | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/search/message-new`
**Summary**: Поиск сообщений (новый)  
**Operation ID**: `0f2086c8cd63357c4a05b35a7711e34d`  

Поиск сообщений чатов и ответов тредов: то же, что `/search` с `type=MESSAGE`, но быстрее. Совпадения ищутся сначала за 30 дней, затем за 180, затем за всё время — пока не наберётся страница; порядок — от новых к старым. На запрос один бюджет времени: если он вышел, возвращается то, что успели найти (список может быть короче `limit`). Следующая страница — `before` = `hash` последнего сообщения выдачи; `has_more` говорит, есть ли она. Точное число результатов не считается. Строка поиска ищется с учётом раскладки клавиатуры. Область: `server_id` — только чаты этого сервера арены, `scope=private` — только чаты вне серверов (личные и групповые); без них — все чаты пользователя. В чатах сервера ищется вся история, видимая в ленте (право роли «История сообщений»), и только при статусе ACTIVE на сервере.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | Yes | Строка поиска, минимум 3 символа |
| `before` | `query` | `string` | No | Курсор: hash сообщения, после которого продолжить (обычно последнее в предыдущей выдаче). Выдача — строго старше него, `offset` не применяется |
| `offset` | `query` | `integer` | No | Смещение для пагинации (совместимость с /search; вместо него — `before`) |
| `scope` | `query` | `string` | No | Область: `private` — только чаты вне серверов арены. Не вместе с `server_id` |
| `server_id` | `query` | `string` | No | Область: только чаты сервера арены с этим id (uuid). Не член сервера или не ACTIVE — пустая выдача. Не вместе с `scope` |
| `limit` | `query` | `integer` | No | Максимум записей, не более 50 |

---

<a id="tag-section"></a>
## Tag: Section

### `GET` `/section`
**Summary**: Список секций  
**Operation ID**: `bb3e11d170d8f1e4389bca13c03e8542`  

Возвращает секции текущего пользователя в порядке `position`. Ответ может отдаваться из кэша до 15 секунд и сбрасывается при любой правке секций.

### `POST` `/section`
**Summary**: Добавление секции  
**Operation ID**: `0d131e5868782446e292a7eae46f76d4`  

Создаёт пользовательскую секцию (type=CUSTOM) и возвращает её `id`. Все значения передаются в query (тело запроса не читается). Пустой `title` сохраняется как пустая строка.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `query` | `string` | No | Название секции: не более 255 символов. Символы не фильтруются, обрезки нет: значение длиннее завершается ошибкой сервера (500) вместо 4xx. Пустая строка допустима. |
| `position` | `query` | `number` | No | Позиция при сортировке секций: `0` — самая верхняя. Не передано ⇒ позиция 500, то есть секция ставится в конец списка. |
| `sort` | `query` |  | No | Тип сортировки чатов внутри секции: неизвестное значение ⇒ значение по умолчанию. |
| `show` | `query` |  | No | Что показывать в секции: неизвестное значение ⇒ значение по умолчанию. |

### `PUT` `/section`
**Summary**: Настройки для всех секций  
**Operation ID**: `b831ad20a0149dc6c9a6125cf45352cb`  

Применяет тип сортировки и/или отображение сразу ко всем секциям пользователя. Если не передано ни одного значения, ничего не меняется — при этом возвращается `false` с кодом 200, а не ошибка 4xx. Неизвестное значение `sort`/`show` молча игнорируется.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sort` | `query` | `Ref: Types-Section-Sort` | No | Тип сортировки чатов внутри секций: допустимы только значения enum, неизвестное значение молча игнорируется (ошибки нет). |
| `show` | `query` | `Ref: Types-Section-Show` | No | Отображение секций: неизвестное значение молча игнорируется (ошибки нет). |

### `DELETE` `/section/chat/{hash}`
**Summary**: Удалить секцию у чата (Будет назначение базовый секции)  
**Operation ID**: `19cace264e44ca03ae9d9bd0efd1e7c6`  

Снимает с чата назначенную секцию — чату назначается базовая секция. Возвращает `true`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID чата, у которого снимается секция. Пустой или невалидный UUID ⇒ SECTION_0009, снять не удалось ⇒ SECTION_0010. |

### `PUT` `/section/chat/{hash}/position`
**Summary**: Задать личную позицию чата в «Избранном»  
**Operation ID**: `1462849fafa13d88d634178c107db0f0`  

Устанавливает личную позицию чата в секции «Избранное» (STARRED) текущего пользователя — ручной порядок, который фронт считает серединой между соседями. Позиция личная: у других пользователей порядок не меняется. Позиция принадлежит секции: при переносе чата из «Избранного» она сбрасывается, а при возврате чат встанет в конец, а не на старое место. Дубликаты позиций допустимы. После установки пользователю на все его устройства уходит событие `section-chat-position`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID чата из «Избранного» текущего пользователя. Пустой или невалидный UUID ⇒ SECTION_0009, чат не в «Избранном» (или нет доступа) ⇒ SECTION_0012. |
| `value` | `query` | `number` | Yes | Позиция — любое число (в том числе 0 и дробное). Не передан ⇒ SECTION_0011. |

### `PUT` `/section/default`
**Summary**: Сбросить настройки секций  
**Operation ID**: `b0629bba429c59c36f59420a51631ec1`  

Сбрасывает сортировку и/или отображение сразу у всех секций пользователя. Если не передан ни один флаг, ничего не меняется — при этом возвращается `false` с кодом 200, а не ошибка 4xx.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sort_default` | `query` | `boolean` | No | Сбросить сортировку к значению по умолчанию. |
| `show_default` | `query` | `boolean` | No | Сбросить отображение к значению по умолчанию. |

### `DELETE` `/section/{hash}`
**Summary**: Удаление секции  
**Operation ID**: `3497114d22183db4a20853de47b58371`  

Удаляет секцию текущего пользователя. Чаты, закреплённые за секцией, остаются — им назначается базовая секция. Возвращает `true`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID секции пользователя. Пустой или невалидный UUID ⇒ SECTION_0002, удалить не удалось ⇒ SECTION_0003. |

### `GET` `/section/{hash}`
**Summary**: Получение секции  
**Operation ID**: `9276177d20b3ebda6388e9e660ab4911`  

Возвращает секцию текущего пользователя по её идентификатору: `id`, `title`, `type`, `position`, `sort`, `show`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID секции пользователя. Пустой или невалидный UUID ⇒ SECTION_0007, чужая или несуществующая секция ⇒ SECTION_0008. |

### `PUT` `/section/{hash}`
**Summary**: Редактировать секцию  
**Operation ID**: `7a691a2ef7267631f579268debceb0f8`  

Частичное редактирование секции пользователя: изменяются только переданные значения, возвращает `true`. После правки пользователю уходит событие `section-edit`, а кэш списка секций (до 15 секунд) сбрасывается — новый порядок виден сразу.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID секции пользователя. Пустой UUID, чужая или несуществующая секция ⇒ SECTION_0004. |
| `title` | `query` | `string` | No | Новое название секции, не более 255 символов: значение длиннее завершается ошибкой сервера (500) вместо 4xx. Пустая строка и не переданное значение игнорируются — название нельзя очистить этим запросом. Игнорируется для служебных секций (type ≠ CUSTOM). |
| `position` | `query` | `number` | No | Новая позиция секции, `0` — самая верхняя в списке. Не передано ⇒ позиция не меняется. Пустое или нечисловое значение приводится к `0`. |
| `sort` | `query` | `Ref: Types-Section-Sort` | No | Тип сортировки: допустимы только значения enum, неизвестное значение молча игнорируется (ошибки нет) — поле не обновляется. |
| `show` | `query` | `Ref: Types-Section-Show` | No | Отображение секции: неизвестное значение молча игнорируется (ошибки нет) — поле не обновляется. |
| `sort_default` | `query` | `boolean` | No | Сбросить сортировку к значению по умолчанию — перекрывает `sort` этого же запроса. |
| `show_default` | `query` | `boolean` | No | Сбросить отображение к значению по умолчанию — перекрывает `show` этого же запроса. |

### `PUT` `/section/{hash}/{hash_subject}`
**Summary**: Назначить секцию на чат  
**Operation ID**: `585cc5b177d7324b9980292da6a6f5f4`  

Привязывает чат к секции пользователя. Возвращает `true`. Если у текущего пользователя нет компании — OTHER_0999 (404).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID секции пользователя. Пустой или невалидный UUID ⇒ SECTION_0004. |
| `hash_subject` | `path` | `string` | Yes | UUID чата, которому назначается секция. Пустой или невалидный UUID ⇒ SECTION_0005, чужой чат или сбой привязки ⇒ SECTION_0006. |

---

<a id="tag-sso"></a>
## Tag: Sso

### `GET` `/sso`
**Summary**: Список  
**Operation ID**: `7f5ef64a9cd5b5ab3d710a084597c194`  

### `POST` `/sso`
**Summary**: Создать  
**Operation ID**: `96f143edee72466770484217aececaba`  

Создаёт конфигурацию SSO для компании (только владелец или администратор) и возвращает её объект. Тип конфигурации может быть только `OIDC`. Проверяются все поля сразу: в `errCode` попадает первая ошибка, полный разбор по полям — в `fields` (список невалидных значений `email_domains` — в `fields[].value`).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | Yes | Наименование конфигурации SSO: 5–64 символа. Пустое значение — `SSO_0020`, значение вне диапазона длины — `SSO_0050`. Пробелы по краям снимаются только при проверке, сохраняется и возвращается исходная строка. |
| `type` | `body (multipart/form-data)` | `string` | Yes | Тип |
| `email_domains` | `body (multipart/form-data)` | Array of `string` | No | Домены почты, при которых показывается эта конфигурация. Количество не ограничено. Пустые значения и дубликаты отбрасываются, значения приводятся к нижнему регистру и обрезаются по краям; невалидные возвращаются в `fields[].value` с кодом `SSO_0054`. |
| `enable_user_creation` | `body (multipart/form-data)` | `boolean` | No | Создавать пользователя в компании при первом входе через SSO. Не передано — `false`. |
| `client_id` | `body (multipart/form-data)` | `string` | No | `client_id` из IdP (OIDC). Обязателен: пустой или состоящий из пробелов — `SSO_0051`. Ограничений по длине нет, значение сохраняется без изменений. |
| `client_secret` | `body (multipart/form-data)` | `string` | No | `client_secret` из IdP (OIDC). Необязателен: у public client его нет. Ограничений по длине и формату нет, значение сохраняется без изменений. |
| `discovery_url` | `body (multipart/form-data)` | `string` | No | Discovery-URL IdP (OIDC), обязателен: пустой — `SSO_0052`, не-URL или пустой хост — `SSO_0053`. Допустимы только схемы `http` и `https`, длина не ограничена. Указывается issuer IdP (например, `https://accounts.google.com` или `https://keycloak.example.com/realms/lenza`) либо полный URL документа `/.well-known/openid-configuration`. Endpoints (authorize/token/JWKS) определяются автоматически по OIDC Discovery; `issuer` в документе должен совпадать с настроенным. |

### `GET` `/sso/callback`
**Summary**: Обратный вызов  
**Operation ID**: `2cd27a057512444079478b9c9dadf63f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `state` | `query` | `string` | Yes | CSRF |
| `code` | `query` | `string` | Yes | Код |

### `GET` `/sso/login`
**Summary**: Список SSO по почте  
**Operation ID**: `8226b199fa97f2e38e1fb10cb4ddd465`  

Возвращает конфигурации SSO, подходящие для указанной почты или домена. Достаточно передать что-то одно: `email` или `domain`; если не передано ничего — `SSO_0009`, если подходящих конфигураций нет — `SSO_0011`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | No | Почта пользователя, например `ivan@example.com`. Ограничений по длине нет; некорректное значение приравнивается к не переданному. |
| `domain` | `query` | `string` | No | Домен почты без `@`, например `example.com`. Ограничений по длине и формату нет: значение ищется как точное совпадение со списком доменов конфигураций SSO. |

### `GET` `/sso/status/{hash}`
**Summary**: Проверка запроса  
**Operation ID**: `fe5cf4a6e22ab2a3e875668663385565`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `DELETE` `/sso/{hash}`
**Summary**: Удалить  
**Operation ID**: `72b68eb49d06e1306903d6ceb6684b07`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `GET` `/sso/{hash}`
**Summary**: Получить  
**Operation ID**: `dce6bbc2fd0494a6fa21535f7cfe40bb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `PATCH` `/sso/{hash}`
**Summary**: Изменить  
**Operation ID**: `04588d5d1cf0a2b38818718f35af8ad2`  

Частично обновляет конфигурацию SSO (только владелец или администратор компании-владельца) и возвращает её объект. Обновляются только присланные поля; `status` — `ACTIVE`/`DISABLED`, пустая строка означает «не менять», нераспознанное значение — `SSO_0055`. Поля OIDC (`client_id`, `client_secret`, `discovery_url`) принимаются только у конфигурации типа `OIDC`, после чего вся конфигурация валидируется целиком. Ошибки собираются все сразу: в `errCode` — первая, разбор по полям — в `fields`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | UUID конфигурации SSO. Пустой или невалидный UUID, а также несуществующая конфигурация дают `SSO_0014`. |
| `title` | `body (multipart/form-data)` | `string` | No | Новое наименование конфигурации SSO: 5–64 символа; не прислано — остаётся прежним. Пустое значение — `SSO_0020`, значение вне диапазона длины — `SSO_0050`. Пробелы по краям снимаются только при проверке: сохраняется и возвращается исходная строка. |
| `status` | `body (multipart/form-data)` | `string` | No | Статус |
| `email_domains` | `body (multipart/form-data)` | Array of `string` | No | Домены почты, при которых показывается эта конфигурация; `null` — оставить как было. Количество не ограничено. Пустые значения и дубликаты отбрасываются, значения приводятся к нижнему регистру и обрезаются по краям; невалидные возвращаются в `fields[].value` с кодом `SSO_0054`. |
| `enable_user_creation` | `body (multipart/form-data)` | `boolean` | No | Создавать пользователя в компании при первом входе через SSO. Не передано — `false`. |
| `client_id` | `body (multipart/form-data)` | `string` | No | `client_id` из IdP (OIDC); обновляется только если прислан. Пустой или из одних пробелов — `SSO_0051`. Ограничений по длине нет, значение сохраняется без изменений. |
| `client_secret` | `body (multipart/form-data)` | `string` | No | `client_secret` из IdP (OIDC); обновляется только если прислан. Необязателен: у public client его нет. Ограничений по длине и формату нет, значение сохраняется без изменений. |
| `discovery_url` | `body (multipart/form-data)` | `string` | No | Discovery-URL IdP (OIDC); обновляется только если прислан. Пустой — `SSO_0052`, не-URL или пустой хост — `SSO_0053`. Допустимы только схемы `http` и `https`, длина не ограничена. Указывается issuer IdP (например, `https://accounts.google.com` или `https://keycloak.example.com/realms/lenza`) либо полный URL документа `/.well-known/openid-configuration`. Endpoints (authorize/token/JWKS) определяются автоматически по OIDC Discovery; `issuer` в документе должен совпадать с настроенным. |

### `POST` `/sso/{hash}/check`
**Summary**: Проверка SSO  
**Operation ID**: `9401e3dbb041b7ccb2238ac9bfc777ae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `GET` `/sso/{hash}/login`
**Summary**: Выполнить вход  
**Operation ID**: `49be589c97ab21fd0f4a5a8cc1d55e15`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

---

<a id="tag-sticker"></a>
## Tag: Sticker

### `POST` `/sticker`
**Summary**: Создать  
**Operation ID**: `46095995b5052344a156320f21d9111b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | Yes |  |
| `private` | `body (multipart/form-data)` | `boolean` | No |  |
| `type` | `body (multipart/form-data)` | `string` | Yes |  |
| `format` | `body (multipart/form-data)` | `string` | Yes |  |
| `link` | `body (multipart/form-data)` | `string` | Yes |  |

### `GET` `/sticker/by-link/{link}`
**Summary**: Информация по link  
**Operation ID**: `368696f556c9b16c6ec4d2d4cd160558`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `path` | `string` | Yes |  |

### `GET` `/sticker/catalog`
**Summary**: Каталог  
**Operation ID**: `e86277575f83601554a14bdca7a95f7f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/sticker/installed`
**Summary**: Установленные  
**Operation ID**: `b3e5a1023456f587b5b92c3848e969be`  

### `DELETE` `/sticker/item/{hash}`
**Summary**: Удалить  
**Operation ID**: `96500f8ec52f29b9bcccae22e7b5ca36`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/sticker/item/{hash}` *(DEPRECATED)*
**Summary**: Изменить  
**Operation ID**: `1af0888e4cc307eaabc10ce4586a41f9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/sticker/managed`
**Summary**: Управляемые мной  
**Operation ID**: `c3089f752157a1fe0ee6a4dbcd01e473`  

### `DELETE` `/sticker/{hash}`
**Summary**: Удалить  
**Operation ID**: `330b0df075004d5a4208313aec3dc377`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `GET` `/sticker/{hash}`
**Summary**: Информация по id  
**Operation ID**: `1025d67c7f228f87fff8c948da4951a3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PATCH` `/sticker/{hash}`
**Summary**: Изменить  
**Operation ID**: `b852e3f94e93eaf38ae2b5a744a6139f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `body (multipart/form-data)` | `string` | No |  |
| `private` | `body (multipart/form-data)` | `boolean` | No |  |
| `link` | `body (multipart/form-data)` | `string` | No |  |

### `DELETE` `/sticker/{hash}/install`
**Summary**: Удалить  
**Operation ID**: `c4174d8df6d78881c2e32d87d09e4d43`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/sticker/{hash}/install`
**Summary**: Установить  
**Operation ID**: `e052133bfc995a688d0f7051da707cb2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/sticker/{hash}/item` *(DEPRECATED)*
**Summary**: Создать  
**Operation ID**: `f39cd6ff55281f12b21ca3ad6944107e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `emoji` | `body (multipart/form-data)` | `string` | Yes |  |
| `position` | `body (multipart/form-data)` | `number` | No |  |
| `file_id` | `body (multipart/form-data)` | `string` | No |  |

---

<a id="tag-storage"></a>
## Tag: Storage

### `GET` `/storage` *(DEPRECATED)*
**Summary**: Список папок и листов  
**Operation ID**: `92d7dc0f53c5abe41898845c5040abd4`  

### `POST` `/storage/folder` *(DEPRECATED)*
**Summary**: Создать папку  
**Operation ID**: `4e2e5b475a2d9de7674bfc99ef8cc1ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | No |  |
| `position` | `body (multipart/form-data)` | `number` | No |  |
| `is_private` | `body (multipart/form-data)` | `boolean` | No |  |
| `users` | `body (multipart/form-data)` | Array of `string` | No |  |

### `GET` `/storage/folder/{folder_hash}` *(DEPRECATED)*
**Summary**: Информация о папке  
**Operation ID**: `f8658afd04f40dfc441ecb1ee8b6e5b8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |

### `PUT` `/storage/folder/{folder_hash}/is_private` *(DEPRECATED)*
**Summary**: Редактировать папку  
**Operation ID**: `f5b2a4476f8a371dce6207617ff89ab8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `is_private` | `body (multipart/form-data)` | `boolean` | Yes |  |

### `POST` `/storage/folder/{folder_hash}/sheet` *(DEPRECATED)*
**Summary**: Создать лист  
**Operation ID**: `91e2fefedf16f8de2b0649e78e3f9d4a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `title` | `body (multipart/form-data)` | `string` | No |  |
| `position` | `body (multipart/form-data)` | `number` | No |  |
| `is_private` | `body (multipart/form-data)` | `boolean` | No |  |
| `users` | `body (multipart/form-data)` | Array of `string` | No |  |

### `PUT` `/storage/folder/{folder_hash}/title` *(DEPRECATED)*
**Summary**: Редактировать папку  
**Operation ID**: `e8ff8d34831098ea906d204f1d029881`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `title` | `body (multipart/form-data)` | `string` | Yes | Наименование |

### `PUT` `/storage/folder/{folder_hash}/user/{user_hash}/role` *(DEPRECATED)*
**Summary**: Изменить роль пользователя в папке  
**Operation ID**: `f614a36de7a704691e1937305ac92ead`  

Произойдет изменение во всех вложенных листах

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `role` | `body (multipart/form-data)` | `string` | Yes |  |

### `POST` `/storage/folder/{folder_hash}/users` *(DEPRECATED)*
**Summary**: Добавить пользователей в папку  
**Operation ID**: `4cd47a0c7da3ea978443657276c99933`  

Так же все эти пользователи будут добавлены в листы

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes |  |

### `PUT` `/storage/item/{item_hash}/move` *(DEPRECATED)*
**Summary**: Переместить файл  
**Operation ID**: `186d2911bbc6ac4d29324a579444d3df`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_hash` | `path` | `string` | Yes |  |
| `sheet_id` | `body (multipart/form-data)` | `string` | Yes |  |

### `PUT` `/storage/item/{item_hash}/name` *(DEPRECATED)*
**Summary**: Переименовать файл  
**Operation ID**: `d2f512818beb0f5e1d488d3d1dc4d11b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_hash` | `path` | `string` | Yes |  |
| `name` | `body (multipart/form-data)` | `string` | Yes |  |

### `DELETE` `/storage/sheet/{folder_hash}/user/{user_hash}` *(DEPRECATED)*
**Summary**: Удалить пользователя из папки  
**Operation ID**: `365928760e91aef1df6cd5002a048f09`  

Произойдет удаление во всех вложенных листах

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |

### `GET` `/storage/sheet/{sheet_hash}` *(DEPRECATED)*
**Summary**: Информация по листу  
**Operation ID**: `20ea1542ccba9aeab5d052ca4208c33d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |

### `PUT` `/storage/sheet/{sheet_hash}/is_private` *(DEPRECATED)*
**Summary**: Редактировать лист  
**Operation ID**: `50918daf753e26478d66d7a2a115f2b7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `is_private` | `body (multipart/form-data)` | `boolean` | No |  |

### `GET` `/storage/sheet/{sheet_hash}/item` *(DEPRECATED)*
**Summary**: Список файлов по листу  
**Operation ID**: `64f8c820816f7400607e9edb38b57665`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |

### `PUT` `/storage/sheet/{sheet_hash}/title` *(DEPRECATED)*
**Summary**: Редактировать лист  
**Operation ID**: `10bec6569903ea3a1427b5e7b9d473cd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `title` | `body (multipart/form-data)` | `string` | Yes | Наименование |

### `DELETE` `/storage/sheet/{sheet_hash}/user/{user_hash}` *(DEPRECATED)*
**Operation ID**: `948569dc66cb25000a1e6c3da88a8c92`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |

### `PUT` `/storage/sheet/{sheet_hash}/user/{user_hash}/role` *(DEPRECATED)*
**Summary**: Изменить роль пользователя в листе  
**Operation ID**: `f3d206ff29558792525388e27723ec7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `role` | `body (multipart/form-data)` | `string` | Yes |  |

### `POST` `/storage/sheet/{sheet_hash}/users` *(DEPRECATED)*
**Summary**: Добавить пользователей в лист  
**Operation ID**: `93c3689c4069f20b98e0f293e7da18d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes |  |

---

<a id="tag-sync"></a>
## Tag: Sync

### `GET` `/sync.companyUser` *(DEPRECATED)*
**Operation ID**: `766f581636d38dd4aaddbb3794d56082`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |

### `GET` `/sync.contact`
**Operation ID**: `1be46b718a0dc186a9779f2e216efc79`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |

### `GET` `/sync.message`
**Operation ID**: `23c40e2253dc0a904150e8f6dfb4098d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `subject_hash` | `query` | `string` | No |  |

### `GET` `/sync.messagePin`
**Operation ID**: `55fe9ad8ea24ccea0e5d0a6601e143fd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |

### `GET` `/sync.profile`
**Operation ID**: `719039f5fd469a496ee6008fbb49c6d0`  

### `GET` `/sync.project` *(DEPRECATED)*
**Operation ID**: `611a662252e77f12f380cb2056d52cbe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |

### `GET` `/sync.space` *(DEPRECATED)*
**Operation ID**: `5a12cd8f9ecab1ea8bba5dd089d77bcf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |

### `GET` `/sync/project`
**Operation ID**: `0217024e59cd61049a33d365a07a42cc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |

### `GET` `/sync/space`
**Operation ID**: `a148781fdbbfd11efdeffff21754572e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |

### `GET` `/sync/work`
**Operation ID**: `f2f68873067b70a3e89dfe1e9fbf4860`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |

---

<a id="tag-system"></a>
## Tag: System

### `GET` `/health`
**Summary**: Health  
**Operation ID**: `e65133daf654c976d3c0584c2dd548a3`  

### `GET` `/ready`
**Summary**: Readiness  
**Operation ID**: `253eb5edb2a1d06330af074da50da20f`  

Readiness-проба без сетевых проверок: конфиг собран из secrets, критичные секреты (JWT) и хосты (БД, Redis) на месте. БД, Redis и Centrifugo не опрашиваются.

### `GET` `/system/bridge/chat`
**Summary**: Получить чат  
**Operation ID**: `fa83737e57ba2a3e07fdd4c1b81c9456`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |

### `PATCH` `/system/bridge/chat`
**Summary**: Изменить чат  
**Operation ID**: `1f047bcc6bcc8185d4a0bcbfaa3fdeab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование |
| `users` | `body (multipart/form-data)` | Array of `string` | No | Пользователи |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `POST` `/system/bridge/chat`
**Summary**: Создать чат  
**Operation ID**: `43bc2c9eedbe29103a2d7e15cbbca53e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes | Пользователи |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `GET` `/system/bridge/file/server`
**Summary**: Получить URL для загрузки файла в сообщение  
**Operation ID**: `dc15a127f8b7fba5f35acaed0a1af604`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |

### `DELETE` `/system/bridge/message`
**Summary**: Отменить (удалить) сообщение моста  
**Operation ID**: `d87d8c27f37b3e21830c612a8ef2632e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |

### `GET` `/system/bridge/message`
**Summary**: Получить сообщение  
**Operation ID**: `ea0bb8922acd0cfcb2bcd259e201d9ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор сообщения |
| `max_id` | `query` | `string` | No | Идентификатор сообщения |

### `PATCH` `/system/bridge/message`
**Summary**: Изменить сообщение  
**Operation ID**: `9949be96e5fb23deb3ee953c0ec441a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `content` | `body (multipart/form-data)` | `string` | No | Содержимое сообщения |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | Полный набор вложений (uuid загруженных файлов); пустой массив снимает все |

### `POST` `/system/bridge/message`
**Summary**: Создать сообщение  
**Operation ID**: `3e1af1f6aad1185d68b70dcbe5f128ae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения Ленза |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `chat_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор чата |
| `user_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя |
| `content` | `body (multipart/form-data)` | `string` | No | Содержимое сообщения |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | Список uuid файлов |
| `created_at` | `body (multipart/form-data)` | `integer` | No |  |

### `GET` `/system/bridge/message/chat`
**Summary**: Получить список сообщений по чату  
**Operation ID**: `acf8f2ab22bac657c3a28c3c14c0ba09`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |

### `POST` `/system/bridge/message/read`
**Summary**: Прочитать сообщение  
**Operation ID**: `3dbec61bb2a6d6e3fc6a229911a90eff`  

Сообщения ниже от этого тоже будут прочитаны

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `user_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |

### `GET` `/system/bridge/user`
**Summary**: Получить пользователя  
**Operation ID**: `ea473126254142b7fb510fcda5fe779b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_id` | `query` | `string` | No | Идентификатор пользователя |

### `PATCH` `/system/bridge/user`
**Summary**: Изменить пользователя  
**Operation ID**: `709a250c23b5a94e409dd25a66773ae1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `nickname` | `body (multipart/form-data)` | `string` | No | Имя |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `POST` `/system/bridge/user`
**Summary**: Создать пользователя  
**Operation ID**: `3d1ef89c0ee5c51221741a5f84dbd6cb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `nickname` | `body (multipart/form-data)` | `string` | No | Имя |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `DELETE` `/system/bridge/user/access`
**Summary**: Удалить доступ для пользователя  
**Operation ID**: `eeeb9ff77a9a6c2acd2652db1417f815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `account_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор аккаунта |

### `POST` `/system/bridge/user/access`
**Summary**: Создать доступ для пользователя  
**Operation ID**: `18b60a8ca7b67573e5767e3b3079e9e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `lenza_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя |
| `account_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор аккаунта |

### `POST` `/system/bridge/user/access/sync`
**Summary**: Синхронизировать доступы со списком живых аккаунтов моста  
**Operation ID**: `f4c9df3455e2e05985b8ba6c2a4f7ed1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `account_ids` | `body (multipart/form-data)` | `string` | Yes | JSON-список идентификаторов живых аккаунтов моста |
| `confirm_all_lost` | `body (multipart/form-data)` | `string` | No | Признак удалить все доступы при пустом списке |

### `GET` `/system/chat/{hash}/user`
**Summary**: Список участников/ролей чата  
**Operation ID**: `16416538f05d04e899862665dc259692`  

Backward-compatible chat membership export for notify/presence bootstrap. Default (no parts) returns full legacy payload. Use parts=members for user IDs only, parts=roles_meta for role metadata without nested users, parts=all_messages for members whose effective notification mode is "all messages" (max of global, server and channel settings, as notify projector computes it; guests excluded), and limit/offset to paginate members (all_messages is never paginated).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `key` | `query` | `string` | Yes |  |
| `parts` | `query` | `string` | No | Optional comma-separated response slices: members, roles, roles_meta, all_messages. Omit for legacy full payload (members + roles with users). |
| `offset` | `query` | `integer` | No | Members pagination offset (requires limit > 0). |
| `limit` | `query` | `integer` | No | Members page size. 0 or omitted = return all members (legacy). |

### `GET` `/system/package`
**Operation ID**: `c8e0b743490508dfa0209721950e9cbb`  

### `POST` `/system/report`
**Summary**: Отправить отчет  
**Operation ID**: `3457310568a30f4a0caf290c803d9723`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `message` | `body (multipart/form-data)` | `string` | No |  |
| `attachment` | `body (multipart/form-data)` | `string` | No |  |

### `GET` `/system/test`
**Operation ID**: `900615a2e55702a4098f105c5af43dbb`  

### `POST` `/system/test`
**Operation ID**: `b210c1dbd998a650fcc97a9386d3bab3`  

### `GET` `/system/videorooms/chat_access`
**Operation ID**: `d64c873432f85abe1dd81a493618e5a0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_hash` | `query` | `string` | Yes |  |

### `POST` `/system/videorooms/invite_permissions`
**Summary**: Проверка права приглашать пользователей на звонок  
**Operation ID**: `c1c4de72dde66f165b0cd1e36d1a44df`  

Возвращает хэши получателей, которым можно звонить с учётом их настроек приватности.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `caller_user_hash` | `body (application/json)` | `string` | Yes |  |
| `recipient_user_hashes` | `body (application/json)` | Array of `string` | Yes |  |

### `GET` `/system/videorooms/notes/call`
**Summary**: Чат звонка и роль пользователя (заметки звонка)  
**Operation ID**: `d3ca9824378cdee130fbdc1e45e217dc`  

Чат звонка и роль пользователя в нём для заметок звонка (recorder-core).<br> Имя комнаты LiveKit совпадает с hash чата. Если у комнаты нет чата (room_hash не UUID или чат не найден) — {"response": null} с HTTP 200.<br> role: admin — владелец/администратор чата, участник приватного чата или OWNER/ADMIN компании в чате своей компании; member — участник; none — не участник или неизвестный пользователь.<br> e2ee всегда false; timezone — IANA-пояс пользователя, иначе Europe/Moscow; user_name — nickname → «name surname» → login.<br> chat_title — название чата; null у личного чата, чата с собой и беседы (названия у них нет, клиент собирает его из участников).<br> can_manage_notes — может ли управлять заметками (включать, останавливать, удалять): админ чата или включённое право enable_notes для участников; роль при этом не меняется.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0126 — нет room_hash; SYSTEM_0127 — нет user_hash.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `room_hash` | `query` | `string` | Yes | Имя комнаты LiveKit = hash чата |
| `user_hash` | `query` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |

### `POST` `/system/videorooms/notes/files`
**Summary**: Вложение заметок звонка  
**Operation ID**: `2ee99d96a477a4972dfef71d90d769bb`  

Загрузить вложение для сообщения заметок звонка от имени бота «Заметки звонка».<br> Файл передаётся в теле в base64 и загружается на файловый сервис как обычное вложение (message_file); в ответе — message_file.id для file_ids в /system/videorooms/notes/messages.<br> Идемпотентно по idempotency_key: повтор возвращает тот же file_id без повторной загрузки.<br> Ограничение размера: 7 МиБ после раскодирования (post_max_size = 10M на всё тело запроса).<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0141 — idempotency_key; SYSTEM_0142 — filename; SYSTEM_0143 — content_base64; SYSTEM_0144 — файл слишком большой; SYSTEM_0135 — бот недоступен; SYSTEM_0145 — ошибка загрузки на файловый сервис.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `idempotency_key` | `body (application/json)` | `string` | Yes | Ключ идемпотентности (id сессии заметок) |
| `filename` | `body (application/json)` | `string` | Yes | Имя файла |
| `mime_type` | `body (application/json)` | `string` | No | MIME-тип; по умолчанию application/octet-stream |
| `content_base64` | `body (application/json)` | `string` | Yes | Содержимое файла в base64 |

### `POST` `/system/videorooms/notes/forwarded`
**Summary**: Переслано ли сообщение заметок в чат пользователя (заметки звонка)  
**Operation ID**: `d3023de93dc204b7dca4597d372323a1`  

forwarded = true — пользователь участник чата, куда переслали одно из сообщений заметок (POST /message/{message_hash}/forward/{subject_hash} сохраняет копию готовых заметок с типом MEETING_NOTES и тем же param), и копия не удалена. Пересылка пересылки считается копией исходного сообщения.<br> message_id — hash этой копии (новейшей, если переслали в несколько чатов пользователя): recorder-core отдаёт его получателю как message_id заметки, и из панели заметок тот пересылает дальше копию — исходное сообщение в чате звонка ему недоступно. null при forwarded = false.<br> message_ids — сообщения заметок в чате звонка (у сессии их одно или два), не больше 10; не UUID пропускаются. Неизвестный пользователь или ни одной копии — false.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0127 — user_hash; SYSTEM_0137 — message_ids не передан, не список или длиннее 10.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hash` | `body (application/json)` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |
| `message_ids` | `body (application/json)` | Array of `string` | Yes | Hash сообщений заметок в чате звонка, не больше 10 |

### `POST` `/system/videorooms/notes/messages`
**Summary**: Сообщение заметок звонка в чат  
**Operation ID**: `25ae82e9b5848e1ec33c30147283837c`  

Сообщение бота «Заметки звонка» в чат звонка от recorder-core.<br> Идемпотентно по client_message_id: повтор с тем же id возвращает уже созданное сообщение (message_id = его hash).<br> Упоминания в тексте записаны как «@Имя»; mentions говорит, какой пользователь стоит за именем — по вхождениям «@Имя» ставятся entity MENTION. Неизвестные пользователи и не участники чата остаются текстом.<br> Сообщение получает тип MEETING_NOTES (как MEETING у карточки звонка); payload сохраняется в его param и отдаётся клиенту в сообщении, в /sync.message и в message-add/message-update (Message-View-MeetingNotes: status recording | processing | ready | failed | deleted, started_at, ended_at, чат, участники). file_ids — вложения (message_file.id из /system/videorooms/notes/files).<br> С payload.type = meeting_record это сообщение о записи звонка: тип MEETING_RECORD, param — Message-View-MeetingRecord (record_id, state start | pending | finish, status, record_status, video_ready, итог расшифровки). Правится тем же …/messages/edit.<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0130 — client_message_id; SYSTEM_0131 — text; SYSTEM_0132 — mentions; SYSTEM_0133 — payload; SYSTEM_0134 — file_ids; SYSTEM_0135 — бот недоступен; SYSTEM_0136 — ошибка создания; SYSTEM_0146 — client_message_id занят сообщением другого чата.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `client_message_id` | `body (application/json)` | `string` | Yes | Ключ идемпотентности — UUID (v4/v7), станет hash сообщения |
| `text` | `body (application/json)` | `string` | Yes | Текст сообщения (plain), упоминания как «@Имя» |
| `mentions` | `body (application/json)` | Array of `object` | No | Кому слать уведомление: user_id — hash пользователя, display_name — имя как в тексте |
| `payload` | `body (application/json)` | `object` | No | Произвольный объект → param сообщения |
| `file_ids` | `body (application/json)` | Array of `string` | No | Вложения — message_file.id |

### `POST` `/system/videorooms/notes/messages/edit`
**Summary**: Правка сообщения заметок звонка  
**Operation ID**: `819dd414383f07202890f28a265af6ce`  

Правка текста (и при необходимости payload → param) сообщения бота «Заметки звонка».<br> Правится только сообщение этого бота в указанном чате; участникам уходит обычное событие message-update. Повтор с тем же текстом — штатно.<br> file_ids заменяет вложения сообщения: не передан — вложения не меняются, пустой список — все вложения снимаются (заметки удалены).<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0137 — message_id; SYSTEM_0138 — сообщение не найдено в чате или удалено; SYSTEM_0139 — не сообщение бота заметок; SYSTEM_0131 — text; SYSTEM_0132 — mentions; SYSTEM_0133 — payload; SYSTEM_0134 — file_ids; SYSTEM_0135 — бот недоступен; SYSTEM_0140 — ошибка правки.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `message_id` | `body (application/json)` | `string` | Yes | Hash сообщения (message_id из ответа на отправку) |
| `text` | `body (application/json)` | `string` | Yes | Новый текст (plain) |
| `mentions` | `body (application/json)` | Array of `object` | No | Упоминания, как при отправке |
| `payload` | `body (application/json)` | `object` | No | Новый param сообщения; не передан — не меняется |
| `file_ids` | `body (application/json)` | Array of `string` | No | Вложения сообщения (file_id из загрузки); не передан — не меняются, [] — снять все |

### `POST` `/system/videorooms/notes/roles`
**Summary**: Роль пользователя в чатах (заметки звонка)  
**Operation ID**: `3f0ea90d7fdd484f676e24f2f2894cad`  

Роль пользователя в чатах по списку hash — те же правила, что у role в /system/videorooms/notes/call: admin — владелец или администратор чата, любой участник личного чата, чата с собой и беседы, OWNER/ADMIN компании в чате своей компании; member — остальные участники; none — не участник чата.<br> can_manage_notes — может ли управлять заметками (включать, останавливать, удалять): админ чата или включённое право enable_notes для участников; роль при этом не меняется.<br> POST, а не GET: список может быть длинным. За один запрос — не больше 500 чатов.<br> В ответе только найденные чаты, в порядке запроса: не UUID и удалённые пропускаются; пустой список или неизвестный пользователь — пустой ответ.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0127 — user_hash; SYSTEM_0148 — chat_ids не передан, не список или длиннее 500.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hash` | `body (application/json)` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |
| `chat_ids` | `body (application/json)` | Array of `string` | Yes | Hash чатов, не больше 500 |

### `POST` `/system/videorooms/notes/users`
**Summary**: Имена и аватарки пользователей (заметки звонка)  
**Operation ID**: `22b2e438f3ebd7b6726c0dbac9b1208a`  

Имена и аватарки пользователей по списку hash для панели заметок звонка (recorder-core).<br> POST, а не GET: список может быть длинным. За один запрос — не больше 500 hash.<br> В ответе только найденные пользователи, в порядке запроса: не UUID, неизвестные и удалённые пропускаются, пустой список — пустой ответ.<br> name — nickname → «name surname» → login; avatar_url — главная аватарка (самый маленький размер, 120) или null, если её нет. Ссылка собирается от URL_STORAGE; если он задан без хоста, avatar_url = null.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0147 — user_hashes не передан, не список или длиннее 500.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hashes` | `body (application/json)` | Array of `string` | Yes | Hash пользователей (sub JWT recorder-core), не больше 500 |

### `DELETE` `/system/videorooms/notify`
**Summary**: Отменить звонк  
**Operation ID**: `d63c30fb91e547ffa91bc1d093e20ac9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `body (multipart/form-data)` | `string` | Yes |  |
| `room_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор звонка |
| `recipient_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя кому звонок |
| `payload` | `body (multipart/form-data)` | `string` | No | Дополнительные данные в формате (Обработка на Front) |

### `POST` `/system/videorooms/notify`
**Summary**: Оповестить о звонке  
**Operation ID**: `10b6c7d2b0190cb8799cb11bb177df5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `body (multipart/form-data)` | `string` | Yes |  |
| `room_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор звонка |
| `caller_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя от кого звонок |
| `recipient_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя кому звонок |
| `payload` | `body (multipart/form-data)` | `string` | No | Дополнительные данные в формате (Обработка на Front) |

### `GET` `/system/videorooms/record_access`
**Operation ID**: `256068310abcc864410865109dac26bd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_hash` | `query` | `string` | Yes |  |

### `GET` `/system/videorooms/rights`
**Operation ID**: `4a92181d03836624c7f0416b250e3dd1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_id` | `query` | `string` | Yes |  |
| `room_id` | `query` | `string` | Yes |  |

### `GET` `/system/videorooms/settings`
**Operation ID**: `350b0cccbccc7a0db59b52c070da751d`  

Настройки звонка чата: waiting_room_enabled, external_users_allowed, voice_user_limit (0 — без ограничения)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `room_id` | `query` | `string` | Yes |  |

### `GET` `/version.json`
**Summary**: Deploy version metadata  
**Operation ID**: `c4cc9c51322e1c4d29fb43266de11acf`  

Deploy metadata (channel, git sha, image tag) for ops; does not replace /version.

---

<a id="tag-system-bridge"></a>
## Tag: System_Bridge

### `GET` `/system/bridge/chat`
**Summary**: Получить чат  
**Operation ID**: `fa83737e57ba2a3e07fdd4c1b81c9456`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |

### `PATCH` `/system/bridge/chat`
**Summary**: Изменить чат  
**Operation ID**: `1f047bcc6bcc8185d4a0bcbfaa3fdeab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование |
| `users` | `body (multipart/form-data)` | Array of `string` | No | Пользователи |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `POST` `/system/bridge/chat`
**Summary**: Создать чат  
**Operation ID**: `43bc2c9eedbe29103a2d7e15cbbca53e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор чата |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование |
| `users` | `body (multipart/form-data)` | Array of `string` | Yes | Пользователи |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `GET` `/system/bridge/file/server`
**Summary**: Получить URL для загрузки файла в сообщение  
**Operation ID**: `dc15a127f8b7fba5f35acaed0a1af604`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |

### `DELETE` `/system/bridge/message`
**Summary**: Отменить (удалить) сообщение моста  
**Operation ID**: `d87d8c27f37b3e21830c612a8ef2632e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |

### `GET` `/system/bridge/message`
**Summary**: Получить сообщение  
**Operation ID**: `ea0bb8922acd0cfcb2bcd259e201d9ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор сообщения |
| `max_id` | `query` | `string` | No | Идентификатор сообщения |

### `PATCH` `/system/bridge/message`
**Summary**: Изменить сообщение  
**Operation ID**: `9949be96e5fb23deb3ee953c0ec441a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `content` | `body (multipart/form-data)` | `string` | No | Содержимое сообщения |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | Полный набор вложений (uuid загруженных файлов); пустой массив снимает все |

### `POST` `/system/bridge/message`
**Summary**: Создать сообщение  
**Operation ID**: `3e1af1f6aad1185d68b70dcbe5f128ae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения Ленза |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `chat_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор чата |
| `user_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя |
| `content` | `body (multipart/form-data)` | `string` | No | Содержимое сообщения |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | Список uuid файлов |
| `created_at` | `body (multipart/form-data)` | `integer` | No |  |

### `GET` `/system/bridge/message/chat`
**Summary**: Получить список сообщений по чату  
**Operation ID**: `acf8f2ab22bac657c3a28c3c14c0ba09`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |

### `POST` `/system/bridge/message/read`
**Summary**: Прочитать сообщение  
**Operation ID**: `3dbec61bb2a6d6e3fc6a229911a90eff`  

Сообщения ниже от этого тоже будут прочитаны

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор сообщения |
| `user_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |

### `GET` `/system/bridge/user`
**Summary**: Получить пользователя  
**Operation ID**: `ea473126254142b7fb510fcda5fe779b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_id` | `query` | `string` | No | Идентификатор пользователя |

### `PATCH` `/system/bridge/user`
**Summary**: Изменить пользователя  
**Operation ID**: `709a250c23b5a94e409dd25a66773ae1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `nickname` | `body (multipart/form-data)` | `string` | No | Имя |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `POST` `/system/bridge/user`
**Summary**: Создать пользователя  
**Operation ID**: `3d1ef89c0ee5c51221741a5f84dbd6cb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `nickname` | `body (multipart/form-data)` | `string` | No | Имя |
| `avatar_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор аватарки |

### `DELETE` `/system/bridge/user/access`
**Summary**: Удалить доступ для пользователя  
**Operation ID**: `eeeb9ff77a9a6c2acd2652db1417f815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `account_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор аккаунта |

### `POST` `/system/bridge/user/access`
**Summary**: Создать доступ для пользователя  
**Operation ID**: `18b60a8ca7b67573e5767e3b3079e9e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `max_id` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя |
| `lenza_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя |
| `account_id` | `body (multipart/form-data)` | `string` | Yes | Идентификатор аккаунта |

### `POST` `/system/bridge/user/access/sync`
**Summary**: Синхронизировать доступы со списком живых аккаунтов моста  
**Operation ID**: `f4c9df3455e2e05985b8ba6c2a4f7ed1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `account_ids` | `body (multipart/form-data)` | `string` | Yes | JSON-список идентификаторов живых аккаунтов моста |
| `confirm_all_lost` | `body (multipart/form-data)` | `string` | No | Признак удалить все доступы при пустом списке |

---

<a id="tag-system-videorooms"></a>
## Tag: System_Videorooms

### `GET` `/system/videorooms/chat_access`
**Operation ID**: `d64c873432f85abe1dd81a493618e5a0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_hash` | `query` | `string` | Yes |  |

### `POST` `/system/videorooms/invite_permissions`
**Summary**: Проверка права приглашать пользователей на звонок  
**Operation ID**: `c1c4de72dde66f165b0cd1e36d1a44df`  

Возвращает хэши получателей, которым можно звонить с учётом их настроек приватности.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `caller_user_hash` | `body (application/json)` | `string` | Yes |  |
| `recipient_user_hashes` | `body (application/json)` | Array of `string` | Yes |  |

### `GET` `/system/videorooms/notes/call`
**Summary**: Чат звонка и роль пользователя (заметки звонка)  
**Operation ID**: `d3ca9824378cdee130fbdc1e45e217dc`  

Чат звонка и роль пользователя в нём для заметок звонка (recorder-core).<br> Имя комнаты LiveKit совпадает с hash чата. Если у комнаты нет чата (room_hash не UUID или чат не найден) — {"response": null} с HTTP 200.<br> role: admin — владелец/администратор чата, участник приватного чата или OWNER/ADMIN компании в чате своей компании; member — участник; none — не участник или неизвестный пользователь.<br> e2ee всегда false; timezone — IANA-пояс пользователя, иначе Europe/Moscow; user_name — nickname → «name surname» → login.<br> chat_title — название чата; null у личного чата, чата с собой и беседы (названия у них нет, клиент собирает его из участников).<br> can_manage_notes — может ли управлять заметками (включать, останавливать, удалять): админ чата или включённое право enable_notes для участников; роль при этом не меняется.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0126 — нет room_hash; SYSTEM_0127 — нет user_hash.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `room_hash` | `query` | `string` | Yes | Имя комнаты LiveKit = hash чата |
| `user_hash` | `query` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |

### `POST` `/system/videorooms/notes/files`
**Summary**: Вложение заметок звонка  
**Operation ID**: `2ee99d96a477a4972dfef71d90d769bb`  

Загрузить вложение для сообщения заметок звонка от имени бота «Заметки звонка».<br> Файл передаётся в теле в base64 и загружается на файловый сервис как обычное вложение (message_file); в ответе — message_file.id для file_ids в /system/videorooms/notes/messages.<br> Идемпотентно по idempotency_key: повтор возвращает тот же file_id без повторной загрузки.<br> Ограничение размера: 7 МиБ после раскодирования (post_max_size = 10M на всё тело запроса).<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0141 — idempotency_key; SYSTEM_0142 — filename; SYSTEM_0143 — content_base64; SYSTEM_0144 — файл слишком большой; SYSTEM_0135 — бот недоступен; SYSTEM_0145 — ошибка загрузки на файловый сервис.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `idempotency_key` | `body (application/json)` | `string` | Yes | Ключ идемпотентности (id сессии заметок) |
| `filename` | `body (application/json)` | `string` | Yes | Имя файла |
| `mime_type` | `body (application/json)` | `string` | No | MIME-тип; по умолчанию application/octet-stream |
| `content_base64` | `body (application/json)` | `string` | Yes | Содержимое файла в base64 |

### `POST` `/system/videorooms/notes/forwarded`
**Summary**: Переслано ли сообщение заметок в чат пользователя (заметки звонка)  
**Operation ID**: `d3023de93dc204b7dca4597d372323a1`  

forwarded = true — пользователь участник чата, куда переслали одно из сообщений заметок (POST /message/{message_hash}/forward/{subject_hash} сохраняет копию готовых заметок с типом MEETING_NOTES и тем же param), и копия не удалена. Пересылка пересылки считается копией исходного сообщения.<br> message_id — hash этой копии (новейшей, если переслали в несколько чатов пользователя): recorder-core отдаёт его получателю как message_id заметки, и из панели заметок тот пересылает дальше копию — исходное сообщение в чате звонка ему недоступно. null при forwarded = false.<br> message_ids — сообщения заметок в чате звонка (у сессии их одно или два), не больше 10; не UUID пропускаются. Неизвестный пользователь или ни одной копии — false.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0127 — user_hash; SYSTEM_0137 — message_ids не передан, не список или длиннее 10.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hash` | `body (application/json)` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |
| `message_ids` | `body (application/json)` | Array of `string` | Yes | Hash сообщений заметок в чате звонка, не больше 10 |

### `POST` `/system/videorooms/notes/messages`
**Summary**: Сообщение заметок звонка в чат  
**Operation ID**: `25ae82e9b5848e1ec33c30147283837c`  

Сообщение бота «Заметки звонка» в чат звонка от recorder-core.<br> Идемпотентно по client_message_id: повтор с тем же id возвращает уже созданное сообщение (message_id = его hash).<br> Упоминания в тексте записаны как «@Имя»; mentions говорит, какой пользователь стоит за именем — по вхождениям «@Имя» ставятся entity MENTION. Неизвестные пользователи и не участники чата остаются текстом.<br> Сообщение получает тип MEETING_NOTES (как MEETING у карточки звонка); payload сохраняется в его param и отдаётся клиенту в сообщении, в /sync.message и в message-add/message-update (Message-View-MeetingNotes: status recording | processing | ready | failed | deleted, started_at, ended_at, чат, участники). file_ids — вложения (message_file.id из /system/videorooms/notes/files).<br> С payload.type = meeting_record это сообщение о записи звонка: тип MEETING_RECORD, param — Message-View-MeetingRecord (record_id, state start | pending | finish, status, record_status, video_ready, итог расшифровки). Правится тем же …/messages/edit.<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0130 — client_message_id; SYSTEM_0131 — text; SYSTEM_0132 — mentions; SYSTEM_0133 — payload; SYSTEM_0134 — file_ids; SYSTEM_0135 — бот недоступен; SYSTEM_0136 — ошибка создания; SYSTEM_0146 — client_message_id занят сообщением другого чата.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `client_message_id` | `body (application/json)` | `string` | Yes | Ключ идемпотентности — UUID (v4/v7), станет hash сообщения |
| `text` | `body (application/json)` | `string` | Yes | Текст сообщения (plain), упоминания как «@Имя» |
| `mentions` | `body (application/json)` | Array of `object` | No | Кому слать уведомление: user_id — hash пользователя, display_name — имя как в тексте |
| `payload` | `body (application/json)` | `object` | No | Произвольный объект → param сообщения |
| `file_ids` | `body (application/json)` | Array of `string` | No | Вложения — message_file.id |

### `POST` `/system/videorooms/notes/messages/edit`
**Summary**: Правка сообщения заметок звонка  
**Operation ID**: `819dd414383f07202890f28a265af6ce`  

Правка текста (и при необходимости payload → param) сообщения бота «Заметки звонка».<br> Правится только сообщение этого бота в указанном чате; участникам уходит обычное событие message-update. Повтор с тем же текстом — штатно.<br> file_ids заменяет вложения сообщения: не передан — вложения не меняются, пустой список — все вложения снимаются (заметки удалены).<br> Ошибки: SYSTEM_0027 — key; SYSTEM_0128 — chat_id; SYSTEM_0129 — чат не найден; SYSTEM_0137 — message_id; SYSTEM_0138 — сообщение не найдено в чате или удалено; SYSTEM_0139 — не сообщение бота заметок; SYSTEM_0131 — text; SYSTEM_0132 — mentions; SYSTEM_0133 — payload; SYSTEM_0134 — file_ids; SYSTEM_0135 — бот недоступен; SYSTEM_0140 — ошибка правки.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `chat_id` | `body (application/json)` | `string` | Yes | Hash чата звонка |
| `message_id` | `body (application/json)` | `string` | Yes | Hash сообщения (message_id из ответа на отправку) |
| `text` | `body (application/json)` | `string` | Yes | Новый текст (plain) |
| `mentions` | `body (application/json)` | Array of `object` | No | Упоминания, как при отправке |
| `payload` | `body (application/json)` | `object` | No | Новый param сообщения; не передан — не меняется |
| `file_ids` | `body (application/json)` | Array of `string` | No | Вложения сообщения (file_id из загрузки); не передан — не меняются, [] — снять все |

### `POST` `/system/videorooms/notes/roles`
**Summary**: Роль пользователя в чатах (заметки звонка)  
**Operation ID**: `3f0ea90d7fdd484f676e24f2f2894cad`  

Роль пользователя в чатах по списку hash — те же правила, что у role в /system/videorooms/notes/call: admin — владелец или администратор чата, любой участник личного чата, чата с собой и беседы, OWNER/ADMIN компании в чате своей компании; member — остальные участники; none — не участник чата.<br> can_manage_notes — может ли управлять заметками (включать, останавливать, удалять): админ чата или включённое право enable_notes для участников; роль при этом не меняется.<br> POST, а не GET: список может быть длинным. За один запрос — не больше 500 чатов.<br> В ответе только найденные чаты, в порядке запроса: не UUID и удалённые пропускаются; пустой список или неизвестный пользователь — пустой ответ.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0127 — user_hash; SYSTEM_0148 — chat_ids не передан, не список или длиннее 500.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hash` | `body (application/json)` | `string` | Yes | Hash пользователя (sub JWT recorder-core) |
| `chat_ids` | `body (application/json)` | Array of `string` | Yes | Hash чатов, не больше 500 |

### `POST` `/system/videorooms/notes/users`
**Summary**: Имена и аватарки пользователей (заметки звонка)  
**Operation ID**: `22b2e438f3ebd7b6726c0dbac9b1208a`  

Имена и аватарки пользователей по списку hash для панели заметок звонка (recorder-core).<br> POST, а не GET: список может быть длинным. За один запрос — не больше 500 hash.<br> В ответе только найденные пользователи, в порядке запроса: не UUID, неизвестные и удалённые пропускаются, пустой список — пустой ответ.<br> name — nickname → «name surname» → login; avatar_url — главная аватарка (самый маленький размер, 120) или null, если её нет. Ссылка собирается от URL_STORAGE; если он задан без хоста, avatar_url = null.<br> Ошибки: SYSTEM_0027 — некорректный key; SYSTEM_0147 — user_hashes не передан, не список или длиннее 500.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes | SYSTEM_METHOD_KEY |
| `user_hashes` | `body (application/json)` | Array of `string` | Yes | Hash пользователей (sub JWT recorder-core), не больше 500 |

### `DELETE` `/system/videorooms/notify`
**Summary**: Отменить звонк  
**Operation ID**: `d63c30fb91e547ffa91bc1d093e20ac9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `body (multipart/form-data)` | `string` | Yes |  |
| `room_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор звонка |
| `recipient_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя кому звонок |
| `payload` | `body (multipart/form-data)` | `string` | No | Дополнительные данные в формате (Обработка на Front) |

### `POST` `/system/videorooms/notify`
**Summary**: Оповестить о звонке  
**Operation ID**: `10b6c7d2b0190cb8799cb11bb177df5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `body (multipart/form-data)` | `string` | Yes |  |
| `room_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор звонка |
| `caller_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя от кого звонок |
| `recipient_user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя кому звонок |
| `payload` | `body (multipart/form-data)` | `string` | No | Дополнительные данные в формате (Обработка на Front) |

### `GET` `/system/videorooms/record_access`
**Operation ID**: `256068310abcc864410865109dac26bd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_hash` | `query` | `string` | Yes |  |

### `GET` `/system/videorooms/rights`
**Operation ID**: `4a92181d03836624c7f0416b250e3dd1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `user_id` | `query` | `string` | Yes |  |
| `room_id` | `query` | `string` | Yes |  |

### `GET` `/system/videorooms/settings`
**Operation ID**: `350b0cccbccc7a0db59b52c070da751d`  

Настройки звонка чата: waiting_room_enabled, external_users_allowed, voice_user_limit (0 — без ограничения)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `key` | `query` | `string` | Yes |  |
| `room_id` | `query` | `string` | Yes |  |

---

<a id="tag-team"></a>
## Tag: Team

### `GET` `/team`
**Summary**: Список команд  
**Operation ID**: `7c110906ee02cbad5183524d8792731b`  

Возвращает постраничный список команд компании (`items` + `count`). Владелец и администраторы видят все команды компании, остальные — только команды, участником или получателем доступа которых они являются. Служебные команды type=GENERAL в выборку не попадают.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `order` | `query` | `string` | No | Порядок сортировки: всё, что не `ASC`, трактуется как DESC. |
| `sort` | `query` | `string` | No | Поле сортировки: `title`, `created_at` или `count_users`. Некорректное значение ⇒ сортировка по `title`. |
| `s` | `query` | `string` | No | Строка поиска по `title` и `mention`: ищется как подстрока, регистр не важен; спецсимволы подстановки (`%`, `_`) трактуются буквально. |
| `date` | `query` | `integer` | No | Фильтр «изменено начиная с» (unix timestamp). Нечисловое значение приводится к 0, то есть фильтр не применяется. |
| `user_hash` | `query` | `string` | No | Фильтр по участнику (UUID пользователя); невалидный UUID ⇒ фильтр не применяется. |
| `offset` | `query` | `integer` | No | Смещение. Отрицательное или нечисловое ⇒ 0. |
| `limit` | `query` | `integer` | No | Размер страницы. Вне диапазона 1–100 молча заменяется на 100. |

### `POST` `/team`
**Summary**: Создать команду  
**Operation ID**: `d1d81828d55fb52040bb770388683078`  

Создаёт пользовательскую команду (type=CUSTOM) в компании текущего пользователя и возвращает её объект. Создатель автоматически получает доступ к команде. Право создавать команды зависит от настройки компании `who_can_create_team`: TEAM_0022 для владельца, TEAM_0023 для владельца и администраторов. Без компании у текущего пользователя — TEAM_0072. Поля `title`, `description` и `mention` при превышении лимита молча обрезаются — ошибки не будет.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование команды: не более 255 символов; HTML-теги вырезаются, пробелы по краям срезаются. Значение длиннее 255 символов молча урезается до 255 (ошибки не будет). |
| `description` | `body (multipart/form-data)` | `string` | No | Описание команды: не более 1024 символов. HTML-теги вырезаются, пробелы по краям срезаются, значение длиннее 1024 символов молча урезается до 1024. |
| `mention` | `body (multipart/form-data)` | `string` | No | Имя для @упоминания: не более 32 символов, всё длиннее молча урезается. Ведущий `@` и пробелы по краям снимаются, пробелы внутри заменяются на `_`. Уникально среди команд компании — занятое имя даёт TEAM_0035. Регистр и прочие символы не проверяются, отдельного лимита на формат нет. |
| `show_separate` | `body (multipart/form-data)` | `boolean` | No | Показывать разделитель списка участников. Всё, что не `true`/`1`, приводится к `false`. |
| `allow_mention` | `body (multipart/form-data)` | `boolean` | No | Разрешить упоминание команды через @. Всё, что не `true`/`1`, приводится к `false`. |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет команды (hex-строка, например `#3B82F6`). Не более 50 байт, иначе TEAM_0055. Формат значения не проверяется. |
| `private` | `body (multipart/form-data)` | `boolean` | No | Приватная команда (видна только участникам). Всё, что не `true`/`1`, приводится к `false`. |

### `GET` `/team/chat/{chat_hash}`
**Operation ID**: `49c3fc31990e49612ecbe2c84ea3cf55`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_hash` | `path` | `string` | Yes |  |

### `GET` `/team/check/mention`
**Summary**: Проверка упоминания  
**Operation ID**: `281760611cee439b83c5baa63773ed40`  

Проверяет, свободно ли имя для @упоминания среди команд компании. Возвращает нормализованное значение (`@` и пробелы по краям сняты, пробелы внутри заменены на `_`, не более 32 символов) и признак `free`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | UUID команды, которую исключить из проверки (текущая). Невалидный UUID ⇒ ничего не исключается. |
| `mention` | `query` | `string` | Yes | Имя для проверки. Непустое; после нормализации (снять `@`, пробелы→`_`) не более 32 символов, всё длиннее молча отбрасывается. Пустое ⇒ TEAM_0019. |

### `GET` `/team/user/allow_invite`
**Summary**: Кого можно добавить в команду  
**Operation ID**: `b3e7d3e46533ac895b3c489cf3225f48`  

Постраничный поиск пользователей, которых можно пригласить в команду: своей компании или добавленных в контакты (`items`). Блокированные и удалённые пользователи исключаются. Пустой `s` — TEAM_0069, нет компании у текущего пользователя — TEAM_0071.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | Yes | Строка поиска: обязательна, пустое значение ⇒ TEAM_0069. Формат `login@domain` ищется точно, иначе каждое слово ищется как подстрока по `nickname` (с транслитерацией в обе стороны), а также по `login` и `job_position`; регистр не важен. |
| `offset` | `query` | `integer` | No | Смещение. Отрицательное или нечисловое ⇒ 0. |
| `limit` | `query` | `integer` | No | Размер страницы. Вне диапазона 1–30 молча заменяется на 30. |

### `DELETE` `/team/{hash}`
**Summary**: Удалить команду  
**Operation ID**: `08cc0d5f223d72bbf81dcda1e6cd4c64`  

Помечает команду удалённой (soft delete). Команда должна существовать и быть доступна текущему пользователю. Возвращает `true`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |

### `GET` `/team/{hash}`
**Summary**: Карточка команды  
**Operation ID**: `09604d2dab527fb41045623ce74b97f9`  

Возвращает объект команды по её идентификатору: название, упоминание, цвет, признаки `show_separate`/`allow_mention`/`private`, доступ и состав. Если команды нет в зоне видимости текущего пользователя — TEAM_0007.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |

### `PUT` `/team/{hash}`
**Summary**: Редактировать команду  
**Operation ID**: `1263f040c0f241cabbbbc9a574eeaf43`  

Частичное редактирование команды: изменяются только переданные поля, возвращает объект команды. Поля `title`, `description` и `mention` при превышении лимита молча обрезаются — ошибки не будет.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). Команда должна быть доступна текущему пользователю, иначе TEAM_0003. |
| `title` | `body (multipart/form-data)` | `string` | No | Наименование команды: не более 255 символов; HTML-теги вырезаются, пробелы по краям срезаются. Значение длиннее 255 символов молча урезается до 255 (ошибки не будет). |
| `description` | `body (multipart/form-data)` | `string` | No | Описание команды: не более 1024 символов. HTML-теги вырезаются, пробелы по краям срезаются, значение длиннее 1024 символов молча урезается до 1024. |
| `mention` | `body (multipart/form-data)` | `string` | No | Имя для @упоминания: не более 32 символов, всё длиннее молча урезается. Ведущий `@` и пробелы по краям снимаются, пробелы внутри заменяются на `_`. Уникально среди команд компании — занятое имя даёт TEAM_0049. Регистр и прочие символы не проверяются, отдельного лимита на формат нет. |
| `show_separate` | `body (multipart/form-data)` | `boolean` | No | Показывать разделитель списка участников. Всё, что не `true`/`1`, приводится к `false`. |
| `allow_mention` | `body (multipart/form-data)` | `boolean` | No | Разрешить упоминание команды через @. Всё, что не `true`/`1`, приводится к `false`. |
| `private` | `body (multipart/form-data)` | `boolean` | No | Приватная команда (видна только участникам). Всё, что не `true`/`1`, приводится к `false`. |
| `color` | `body (multipart/form-data)` | `string` | No | Цвет команды (hex-строка, например `#3B82F6`). Не более 50 байт, иначе TEAM_0058. Формат значения не проверяется. |

### `GET` `/team/{hash}/access`
**Operation ID**: `ad726a792678d195c0969266fc9fe403`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `DELETE` `/team/{hash}/access/{user_hash}`
**Operation ID**: `135e5bb53d74794fa801a975036073ea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |

### `POST` `/team/{hash}/access/{user_hash}`
**Operation ID**: `a5dfdec44246e048497742dc98cb6f14`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |

### `DELETE` `/team/{hash}/chat`
**Summary**: Отвязать чаты от команды  
**Operation ID**: `4d5c3a4570013d5f96a5bb68d8a1e75b`  

Массово отвязывает чаты от команды и возвращает список отвязанных привязок. Если не отвязался ни один чат — TEAM_0064.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `subjects` | `body (multipart/form-data)` | Array of `string` | No | UUID чатов, отвязываемых от команды. Невалидные UUID молча отбрасываются; если после фильтрации список пуст — TEAM_0016. |

### `GET` `/team/{hash}/chat`
**Summary**: Чаты команды  
**Operation ID**: `205b54d6e0b445f13771b9a1cfdd385c`  

Постраничный список чатов, привязанных к команде (`items`), в порядке привязки. Команда должна существовать и быть доступна текущему пользователю, иначе TEAM_0033.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `s` | `query` | `string` | No | Строка поиска по названию чата: ищется как подстрока, регистр не важен; спецсимволы подстановки (`%`, `_`) трактуются буквально. |
| `offset` | `query` | `integer` | No | Смещение. Отрицательное или нечисловое ⇒ 0. |
| `limit` | `query` | `integer` | No | Размер страницы. Вне диапазона 1–100 молча заменяется на 100. |

### `POST` `/team/{hash}/chat`
**Summary**: Привязать чаты к команде  
**Operation ID**: `4eeeeeeba4e7600e7c657c2e95a4a73e`  

Массово привязывает чаты к команде и возвращает список привязок. Учитываются только чаты, где пользователь — владелец или администратор. Если не привязался ни один чат — TEAM_0067.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `subjects` | `body (multipart/form-data)` | Array of `string` | No | UUID чатов, привязываемых к команде. Невалидные UUID молча отбрасываются; если после фильтрации список пуст — TEAM_0040. |

### `DELETE` `/team/{hash}/chat/{chat_hash}`
**Operation ID**: `a237b4175935d489abb2def39f49ca63`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |

### `POST` `/team/{hash}/chat/{chat_hash}`
**Operation ID**: `eaaf8f9ba4de267c43d96cc9f6495d8c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |

### `DELETE` `/team/{hash}/user`
**Summary**: Удалить участников из команды  
**Operation ID**: `ec85024822360aa6fb3b1efa8d9a3f3f`  

Массово удаляет пользователей из команды и возвращает список удалённых участников. Требуются права владельца или администратора команды. Если не удалился ни один пользователь — TEAM_0045.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `users` | `body (multipart/form-data)` | Array of `string` | No | UUID пользователей, удаляемых из команды. Невалидные UUID молча отбрасываются; если после фильтрации список пуст — TEAM_0062. |

### `GET` `/team/{hash}/user`
**Summary**: Участники команды  
**Operation ID**: `6b5053c901ed7036bb418b280cb65c24`  

Постраничный список участников команды (`items`). Блокированные и удалённые пользователи исключаются. Команда должна существовать и быть доступна текущему пользователю, иначе TEAM_0032.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `s` | `query` | `string` | No | Строка поиска по участникам: формат `login@domain` ищется точно, иначе — подстрока по `nickname` (с транслитерацией в обе стороны), регистр не важен; спецсимволы подстановки (`%`, `_`) трактуются буквально. |
| `offset` | `query` | `integer` | No | Смещение. Отрицательное или нечисловое ⇒ 0. |
| `limit` | `query` | `integer` | No | Размер страницы. Вне диапазона 1–100 молча заменяется на 100. |

### `POST` `/team/{hash}/user`
**Summary**: Добавить участников в команду  
**Operation ID**: `83ce73bf89595b2daf29a416d8a6f6d0`  

Массово добавляет пользователей в команду и возвращает список добавленных участников. Требуются права владельца или администратора команды. Если не добавился ни один пользователь — TEAM_0048.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор команды (UUID v4). |
| `users` | `body (multipart/form-data)` | Array of `string` | No | UUID пользователей, добавляемых в команду. Невалидные UUID молча отбрасываются; если после фильтрации список пуст — TEAM_0052. |

### `DELETE` `/team/{hash}/user/{user_hash}`
**Operation ID**: `8ebd352f3c4b270280e875d1928728d4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes | хэш пользователя |

### `POST` `/team/{hash}/user/{user_hash}`
**Operation ID**: `9ff4d73ef3f127bae24b1f43934b6502`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes | хэш пользователя |

---

<a id="tag-thread"></a>
## Tag: Thread

### `GET` `/chat/thread/count`
**Summary**: Кол-во тредов  
**Operation ID**: `88d4a3fd6ad0a13e52b7256006e092ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show` | `query` |  | No | Отображение |

### `GET` `/chat/unread`
**Operation ID**: `7c858aabbcb6fd37e379eccd2693ba0b`  

Список непрочитанных в чате/треде

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Идентификатор чата\треда |
| `message_hash` | `query` | `string` | No | Идентификатор сообщения на которое создан тред |
| `message_subject_hash` | `query` | `string` | No | Идентификатор чата сообщения на которое создан тред |
| `work_item_id` | `query` | `integer` | No | Идентификатор задачи на которую создан тред |

### `DELETE` `/chat/{hash}/watcher`
**Summary**: Удаление наблюдателя|ей  
**Operation ID**: `97cd5b25f7b311024f31c7fdfc5b9f7b`  

Удаляет пользователя или пользователей из списка наблюдателей если они там есть

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |

### `GET` `/chat/{hash}/watcher`
**Summary**: Список наблюдателей  
**Operation ID**: `d62415e6d1d55e1c60a09ac0ff62737d`  

Список наблюдателей тредса

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |

### `POST` `/chat/{hash}/watcher`
**Summary**: Добавление наблюдателя|ей  
**Operation ID**: `d325abe77d7958e3808f7f1927a7827b`  

Добавляет пользователя или пользователей в список наблюдателей если их там нету

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |

### `POST` `/message`
**Summary**: Создать сообщение  
**Operation ID**: `e8c216ac24c5d47ea1a844707c95df1f`  

Ответ: hash, created_at_ms, masked. Если сообщение отправлено с тегами (tags[] и/или tag_names[]), в ответ добавляется поле tags — массив объектов тега (Chat-Tag), тот же вид, что в GET /message/{hash}. Без тегов ключ не отдаётся.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `body (multipart/form-data)` | `string` | No | UUID сообщения: создать сообщение с этим идентификатором вместо серверного. Обычно не передаётся. Некорректный UUID трактуется как «не передано» и молча игнорируется. |
| `tmp_key` | `body (multipart/form-data)` | `string` | No | Временный ключ клиента (не идентификатор): по нему клиент сопоставляет ответ с отправленным сообщением. Не более 255 символов. |
| `message_tmp_key` | `body (multipart/form-data)` | `string` | No | Временный ключ создаваемого сообщения при дублировании в чат через `send_to_chat` (не идентификатор). Ограничений по длине нет. |
| `content` | `body (multipart/form-data)` | `string` | No | Текст сообщения либо JSON (`{"title": ..., "text": ..., "entities": [...]}`). Для приглашения персональным упоминанием в треде укажите `threadInvite` в entity упоминания со значением UUID треда или его корневого сообщения. Не более 119 999 символов; лимит считается в байтах, поэтому для UTF-8 фактический предел в 2–4 раза меньше. Всё, что длиннее, молча отбрасывается без ошибки. Для `title` внутри JSON — не более 1999 символов, снятие лишнего работает так же. Пустой текст допустим только при наличии вложений, ссылки или голосового сообщения, иначе `MESSAGE_0084`. |
| `preserve_draft` | `body (multipart/form-data)` | `boolean` | No | Сохранить текущий черновик чата после отправки сообщения. |
| `links[]` | `body (multipart/form-data)` | Array of `string` | No | UUID ссылок (ссылки, созданные заранее через отдельный метод). Невалидные UUID молча отбрасываются. |
| `subject_hash` | `body (multipart/form-data)` | `string` | No | UUID чата. Допустим и UUID сообщения: тогда тред этого сообщения находится или создаётся автоматически. Пустой — ошибка. Некорректный UUID трактуется как «не передано» и молча игнорируется. |
| `send_to_chat` | `body (multipart/form-data)` | `boolean` | No | Продублировать сообщение в чат. Работает только если чат создан на основе сообщения (тред), иначе значение молча сбрасывается. |
| `send_to_chat_hash` | `body (multipart/form-data)` | `string` | No | UUID чата-получателя для `send_to_chat` (не идентификатор сообщения). |
| `voice_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор файла голосового сообщения (числовой, устаревший вариант `voice`). |
| `voice` | `body (multipart/form-data)` | `string` | No | UUID файла голосового сообщения: сообщение получает тип `VOICE`, файл берётся как вложение. |
| `clip` | `body (multipart/form-data)` | `string` | No | [LEN-4837] UUID видеофайла кружка: сообщение получает тип `CLIP`, файл берётся единственным вложением (`attachments` при этом игнорируется). Старый бэк параметр не знает, поэтому клиент шлёт тот же UUID и в `attachments` — там кружок приходит обычным видео. |
| `poll` | `body (multipart/form-data)` | `string` | No | JSON опроса: сообщение получает тип `POLL`. Поля: `question` (обязательно, до 255), `description` (до 1024), `options` (обязательно, 2–12 строк до 100 символов), `type` (`regular`\|`quiz`), `is_anonymous` (по умолчанию true), `allow_multiple`, `allow_add_options`, `allow_revote`, `shuffle_options` (по умолчанию true), `hide_results_until_close` (учитывается только с `close_date`), `close_date` (unix или ISO 8601, в будущем), для `quiz` — `correct_option_ids` (индексы в `options`) и `explanation` (до 200). При пустом `content` текстом сообщения становится вопрос. |
| `waveform` | `body (multipart/form-data)` | `string` | No | Огибающая голосового сообщения — JSON-массив целых: `[12,54,67]`. Тот же массив принимается и в виде списка полей `waveform[]=12&waveform[]=54`. Игнорируется, если не передан `voice`/`voice_id`. |
| `attachments` | `body (multipart/form-data)` | Array of `string` | No | UUID загруженных файлов. Невалидные UUID молча отбрасываются. |
| `spoilers` | `body (multipart/form-data)` | Array of `string` | No | UUID вложений из `attachments`, превью которых скрыть спойлером до нажатия (в ответе и сокет-событии у такого файла появляется `has_media_spoiler: true`). Применяется только к фото и видео, кроме отправленных как документ (`as_document`); прочие UUID молча игнорируются. Список привязан к идентификаторам, а не к позициям: порядок `attachments` на него не влияет. |
| `tags` | `body (multipart/form-data)` | Array of `string` | No | Идентификаторы тегов канала. Теги чужого сервера или недоступные отклоняются с ошибкой; при обязательных тегах в чате пустой список — ошибка. |
| `tag_names` | `body (multipart/form-data)` | Array of `string` | No | Имена тегов без «#». Тег ищется в чате без учёта регистра, при отсутствии создаётся (личка/беседа — любым участником, канал/группа — только владельцем и администраторами). Недопустимые имена молча пропускаются. Работает вместе с tags[]. |
| `bridge_id` | `body (multipart/form-data)` | `string` | No | UUID внешнего моста (bridge): сообщение отправляется от имени связанного внешнего пользователя, а не текущего. |
| `priority` | `body (multipart/form-data)` | `string` | No | Приоритет сообщения: `normal` (по умолчанию), `low` — без звука (доставка и пуш без звука, счётчик непрочитанных и статус чата как обычно), `critical` — пробивает тишину (DND). `critical` обычным пользователям недоступен: запрос отклоняется. Регистр не важен, неизвестное значение молча приводится к `normal`. |

---

<a id="tag-user"></a>
## Tag: User

### `GET` `/user`
**Summary**: Список контактов  
**Operation ID**: `eafa454430fd8b786baaca75afd6ce20`  

Для обычного пользователя возвращает всех по статусу ACTIVE, INVITED         Для гостя возвращает только FRIEND         Если в компании настройка view_contact_book_company, то возвращает только FRIEND

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды |

### `POST` `/user.createChat`
**Summary**: Создает или возвращает идентификатор приватного чата  
**Operation ID**: `ae0c7f660dca6d8438f88bb5023a912d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Идентификатор пользователя |
| `hash` | `query` | `string` | No | Идентификатор пользователя |

### `POST` `/user/add`
**Summary**: Добавить пользователя(ей) в контактную книгу  
**Operation ID**: `5aba3d8deba5380ff07644641a7c1cd5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `message` | `query` | `string` | No | Приветственное сообщение |
| `tmp_key` | `query` | `string` | No | Рандомный ключ. Не является идентификатором |

### `GET` `/user/birthday`
**Summary**: List user birthday  
**Operation ID**: `26e17e40a86c766c4d96965ddfbc3d93`  

### `GET` `/user/by-login/{login}`
**Summary**: Профиль пользователя по логину  
**Operation ID**: `c826725fc83ff46721fcb4ac2373e7c2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `login` | `path` | `string` | Yes | Логин пользователя |

### `GET` `/user/count`
**Summary**: Кол-во контактов в вашей книге  
**Operation ID**: `f6d7a4cf50aaf2d664dde417e3b3255d`  

### `GET` `/user/emoji`
**Operation ID**: `a9fac6a9238d83a589e720e6c6d4b375`  

Список статусов друзей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды |

### `POST` `/user/invite`
**Summary**: Создать приглашение в компанию  
**Operation ID**: `74f35d516324b940286a8ae76262db04`  

Только если стоит подтверждение: Администратору придет сообщение с type=INVITED_REQUEST (Параметры для перевода в поле param:[]: `user_hash`, `user_nickname`, `email`, `reason`, `user_status` — запрашиваемый тип учётки `PARTICIPANT|GUEST|MULTI_GUEST`, `user_expired_at` — Unix-секунды UTC, только для GUEST/MULTI_GUEST, иначе null) и кнопками подтверждения или отмены.<br>  Пользователю после действий администратора придет сообщение с type=INVITED_REQUEST_ACCEPTED или type=INVITED_REQUEST_REJECTED (Параметры для перевода в поле param:[]).<br>  Исходные сообщении у администраторов будут отредактированные с заменой кнопок действия.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `body (multipart/form-data)` | `integer` | No | Идентификатор компании; по умолчанию — компания текущего пользователя. |
| `email` | `body (multipart/form-data)` | Array of `string` | Yes | Список e-mail для приглашения. Лимита на количество нет; невалидные адреса молча отбрасываются, дубликаты удаляются. Если не валиден ни один — USER_0002. |
| `reason` | `body (multipart/form-data)` | `string` | No | Причина добавления: не более 1000 символов, символы после 1000-го отбрасываются без ошибки. Обязательна, если в компании включено подтверждение приглашений. |
| `expired_at` | `body (multipart/form-data)` | `integer` | No | Дата истечения (UTC). После этой даты приглашение переводится в BLOCKED. |
| `status` | `body (multipart/form-data)` | `string` | Yes | Статус пользователя при приглашении |
| `subject` | `body (multipart/form-data)` | Array of `string` | No | Список чатов-назначений; не более одного при status=GUEST. |
| `team` | `body (multipart/form-data)` | Array of `string` | No | Идентификаторы команд; запрещено передавать при status=GUEST и status=MULTI_GUEST. |
| `message` | `body (multipart/form-data)` | `string` | No | Текст приглашения. Для компаний с автоприёмом — не более 128 символов, ссылки и доменные адреса запрещены (иначе USER_0043). Для компаний с подтверждением — до 1000 символов; свыше 1000 сохранение падает с ошибкой сервера (500). Жёсткий maxLength не ставим: лимит зависит от настроек компании. |

### `GET` `/user/online/last`
**Summary**: Дата последнего онлайна  
**Operation ID**: `c5dd840889cad111c8d85eff4bf44b98`  

При передаче нескольких пользователей в ответ придет массив

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Идентификаторы пользователей, если нету вернет всю контактную книгу |

### `GET` `/user/{hash}`
**Summary**: Профиль пользователя  
**Operation ID**: `eab8446f6592eb43e8d65acc0c571e22`  

Для получения display_nickname и ролей сервера нужно передать параметр arena_id

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `arena_id` | `query` | `string` | No | Идентификатор сервера arena |

### `POST` `/user/{hash}`
**Summary**: Добавить пользователя в контактную книгу  
**Operation ID**: `7fa4d68fea566f6936cf7bb1cbefeb5b`  

Только для Арены

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

### `PUT` `/user/{hash}/accept`
**Summary**: Принять заявку  
**Operation ID**: `62441a5f559fc24a8a6773f36a57cf82`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `GET` `/user/{hash}/arena/together`
**Summary**: Общие сервера в которых состоит пользователь  
**Operation ID**: `585f68dcb745737dfaaee09c5e2595fd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `GET` `/user/{hash}/avatar`
**Summary**: Список всех аватарок пользователя  
**Operation ID**: `50c82208708fd27ff015567d89c9d72f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `DELETE` `/user/{hash}/block`
**Summary**: Разблокировать пользователя  
**Operation ID**: `4ee6b3f82de785f24bb16025b86380af`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `POST` `/user/{hash}/block`
**Summary**: Заблокировать пользователя только у себя  
**Operation ID**: `1340d7e5ddf17bb9147ab3a254f7783b`  

Если нету записи в друзьях, то создаст её только с 1 стороны. от запросившего к пользователю

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `GET` `/user/{hash}/chat/owner_or_admin`
**Summary**: Список чатов(всех типов) где пользователь admin || owner  
**Operation ID**: `73bc79e1e0c1c16cd9a3332a7c04ae12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `GET` `/user/{hash}/chat/together`
**Summary**: Общие чаты в которых состоишь ты и пользователь  
**Operation ID**: `7b8470d1c449f8067af906cb9570bd4a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `GET` `/user/{hash}/permissions`
**Summary**: Что можно делать с пользователем  
**Operation ID**: `6dc2b5cad4679b90605755ee34c4e7d9`  

Итог проверки настроек приватности пользователя для текущего пользователя. Сами настройки не отдаются

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `PUT` `/user/{hash}/reject`
**Summary**: Отклонить входящую или отменить исходящую заявку  
**Operation ID**: `50003a795b2a77dbf77659047d3bf823`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |

### `POST` `/user/{hash}/share`
**Summary**: Шаринг контакта в чат  
**Operation ID**: `a2ac0777dc5c87c0de8531f3b1f41e61`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `subject_hash` | `query` | Array of `string` | No | Идентификатор чата |
| `content` | `query` | `string` | No | Сообщение |

### `GET` `/user/{hash}/status`
**Summary**: Получить статус пользователя  
**Operation ID**: `5e6b13ea424fae56b925d09ca8608d60`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-voice"></a>
## Tag: Voice

### `POST` `/voice/push` *(DEPRECATED)*
**Summary**: Создать оповещение на телефон  
**Operation ID**: `8ae3eb102f1fa32eec2e3e1b17cbd8d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_hash` | `body (multipart/form-data)` | `string` | No | Идентификатор пользователя от кого звонок |
| `hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор звонка |
| `user_hash` | `body (multipart/form-data)` | `string` | Yes | Идентификатор пользователя кого оповестить |

### `POST` `/voice/rating`
**Summary**: Сохранение оценки звонка (videoroom)  
**Operation ID**: `600a4bd7549f5dc1bdcbb00b205f436c`  

Публичный save-only метод: тело целиком типизируется по `schema_version`. Сохранённые оценки не возвращаются ни одним методом API.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `schema_version` | `body (application/json)` | `integer` | Yes | Оценка звонка (videoroom), schema_version = 1. Отсутствующие поля приводятся к null/пустому значению. |
| `room_id` | `body (application/json)` | `string` | No |  |
| `call_session_id` | `body (application/json)` | `string` | No |  |
| `rating` | `body (application/json)` | `integer` | No |  |
| `problems` | `body (application/json)` | Array of `string` | No |  |
| `comment` | `body (application/json)` | `string` | No |  |
| `duration_ms` | `body (application/json)` | `integer` | No |  |
| `client` | `body (application/json)` | `object` | No | Клиентские данные оценки звонка (schema_version=1) |

---

<a id="tag-work"></a>
## Tag: Work

### `POST` `/work.addCheckList`
**Summary**: Добавление пункта чек-листа  
**Operation ID**: `3b05eca2df23724c97fbe4a64d4278b4`  

Добавляет пункт чек-листа (`work_item_checklist`) в задачу (`work_item`) и возвращает `id` созданной записи. Нужен доступ к задаче. Ошибки метода («work_id is null», «content is empty», «not found work») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `query` | `string` | No | Случайный ключ клиента: возвращается в уведомлении, чтобы клиент сопоставил ответ со своим запросом. Не является идентификатором. |
| `work_id` | `query` | `integer` | Yes | Идентификатор задачи (`work_item`), в которую добавляется пункт. Обязателен: пустой или 0 — «work_id is null»; недоступная задача — «not found work». |
| `content` | `query` | `string` | Yes | Пункт чек-листа: непустой (пробелы по краям снимаются, полностью пустое — «content is empty»), максимум 1000 символов — символы после 1000-го молча отбрасываются. |
| `user_id` | `query` | `string` | No | UUID ответственного за пункт. Формат не проверяется: неизвестный `hash` приводит к пустому `user_id`. Не передан — ответственный не назначается. |
| `order` | `query` | `number` | No | Позиция сортировки пункта. Не передан или 0 — берётся максимальный порядок по чек-листу задачи, а если пунктов нет — 500. |

### `POST` `/work.addFollower`
**Operation ID**: `8535762b82cdd6766aa7ec3f5ffaa0d6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `user_id` | `query` | `string` | Yes | Support hash |

### `POST` `/work.addProject`
**Summary**: Добавление проекта  
**Operation ID**: `4b3f397db53e0db25c6fa147c3355e92`  

Создаёт проект (`work_project`) внутри спейса и возвращает его объект. Все параметры передаются в query. Состав участников: при `is_public=true` копируется из доступа спейса, при `is_public=false` берётся из `users`. Ошибки метода («space_id is null», «title is null», «avatar not found», «not access space») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `query` | `string` | No | Случайный ключ клиента: возвращается в уведомлении, чтобы клиент сопоставил ответ со своим запросом. Не является идентификатором. |
| `space_id` | `query` | `integer` | Yes | Идентификатор спейса, в котором создаётся проект. Обязателен: пустой или 0 — «space_id is null» (400 без машинного кода). Нужен доступ к спейсу на правах администратора, иначе «not access space». |
| `title` | `query` | `string` | Yes | Название проекта, до 24 символов; символы после 24-го молча отбрасываются. Обязателен: пустое значение — «title is null» (400 без машинного кода). |
| `description` | `query` | `string` | No | Описание проекта, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется — запрос завершается 500 вместо 4xx. Пустое или отсутствующее значение сохраняется как пустая строка. |
| `avatar_id` | `query` | `string` | No | Устаревшее имя параметра аватара: игнорируется, используется `avatar_hash`. Оставлен для совместимости со старыми клиентами. |
| `avatar_hash` | `query` | `string` | No | UUID аватара проекта. Некорректный UUID трактуется как «не передано» и аватар не проверяется; несуществующий — «avatar not found» (400 без машинного кода). |
| `user_id` | `query` | Array of `integer` | No | Сервером не читается: состав участников формируется из `users` (при `is_public=false`) или из доступа спейса (при `is_public=true`). Оставлен для совместимости со старыми клиентами. |
| `is_public` | `query` | `boolean` | No | Публичный проект. Значение по умолчанию — true (если параметр не передан, сервер подставляет true). При true участники копируются из доступа спейса, при false — берутся из `users`. |
| `users` | `query` | Array of `object` | No | Состав участников проекта; используется только при `is_public=false`. Передается строкой с JSON-массивом, по умолчанию пустой массив. Дубликаты по `id` отбрасываются, текущий пользователь дописывается если его нет в списке. |

### `POST` `/work.addProjectField`
**Summary**: Добавление нового Custom поля в проект  
**Operation ID**: `f41d6f8b408d19f82ff8148695d6f330`  

Создаёт custom-поле проекта и возвращает его `id` (UUID). Нужен доступ к проекту, архивный проект недоступен. Ошибки метода («project_id is null», «title is null», «type is null», «incorrect type», «Not found project», «project in archive») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes | Идентификатор проекта. Обязателен: не передан — «project_id is null»; нет доступа — «Not found project»; архивный проект — «project in archive». |
| `title` | `query` | `string` | Yes | Название custom-поля: параметр обязателен (не передан — «title is null»), пустая строка проходит и поле создаётся с пустым названием. Максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. |
| `type` | `query` | `string` | Yes | Тип поля: значение из поддерживаемого списка — иное значение даёт «incorrect type» (400 без машинного кода). |
| `is_required` | `query` | `boolean` | No | Обязательность поля при заведении задачи. Не передан — false. |
| `is_multiple` | `query` | `boolean` | No | Множественность значения поля. Не передан — false. |
| `range_min` | `query` | `number` | No | Нижняя граница диапазона (для типов `RANGE`, `PROGRESS_*`, `MONEY`). Формат числа не проверяется, `range_min`/`range_max` между собой не сверяются. Не передан — граница не задаётся. |
| `range_max` | `query` | `number` | No | Верхняя граница диапазона. Не передан — граница не задаётся. |
| `money_code` | `query` | `string` | No | Код валюты ISO-4217, например `RUB`. Значение приводится к верхнему регистру, формат не проверяется, ограничение 10 символов — значение длиннее не отклоняется, но целиком не сохраняется. Не передан — сохраняется пустая строка. |

### `POST` `/work.addSpace`
**Summary**: Добавление спейса  
**Operation ID**: `34690dcbc2a1fea4c8d784c50def73a8`  

Создаёт спейс (`work_space`), добавляет в него участников и служебную вкладку «List». Текущий пользователь всегда добавляется владельцем, его дубликаты и повторяющиеся `hash` отбрасываются. Возвращает `id` созданного спейса. Ошибки метода отдаются без машинного `errCode` (например, «not found users» при пустом `users`).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `body (application/x-www-form-urlencoded)` | `string` | No | Случайный ключ клиента: возвращается в уведомлении, чтобы клиент сопоставил ответ со своим запросом. Идентификатором не является. |
| `title` | `body (application/x-www-form-urlencoded)` | `string` | Yes | Название спейса. Не более 24 символов; символы после 24-го молча отбрасываются. Пустое или отсутствующее название сохраняется как пустая строка. |
| `users` | `body (application/x-www-form-urlencoded)` | Array of `object` | No | Пользователи спейса и их роли. Обязателен: при отсутствии — ошибка «not found users» (400 без машинного кода). Передается одной строкой с JSON-массивом, в multipart/x-www-form-urlencoded сериализуется без `encoding`. Дубликаты по `hash` отбрасываются, текущий пользователь дописывается владельцем если его нет в списке. |

### `POST` `/work.addStatus` *(DEPRECATED)*
**Summary**: Добавление статуса  
**Operation ID**: `91ff489df8a3875fc027be188b68cba0`  

Добавляет один статус (`work_status`) в проект или в спейс и возвращает `id` созданной записи. Указывается ровно один из `project_id` / `space_id`. Дубликат по названию — «dublicate status». Ошибки метода отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No | Идентификатор проекта, в который добавляется статус. Указывается вместо `space_id`; проект должен быть доступен на правах администратора, иначе «not found project». Ни одного из `project_id`/`space_id` — «space_id or project_id is null». |
| `space_id` | `query` | `integer` | No | Идентификатор спейса, в который добавляется статус. Указывается вместо `project_id`; системный спейс недоступен («space is system, use project_id»), нужен доступ на правах администратора спейса. |
| `title` | `query` | `string` | No | Название статуса: непустое, максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Пустое или отсутствующее — «title is null» (400 без машинного кода). Дубликат названия в рамках проекта/спейса — «dublicate status». |
| `color_name` | `query` | `string` | No | Имя цвета из палитры темы; если не задан или пуст — назначается случайный цвет. Значение в этом методе не проверяется, ограничение — не более 255 символов, значение длиннее целиком не сохраняется. |
| `status` | `query` | `string` | No | Жизненный цикл статуса. Любое иное значение или пропуск трактуются как `active` (флаги `draft`/`done`/`closed` при этом сбрасываются). |

### `POST` `/work.addStatusShablon`
**Summary**: Добавление шаблона статусов  
**Operation ID**: `a8c4ba2e2d48db2dac83d8c49ffb615d`  

Создаёт шаблон статусов (`work_status_shablon`) текущего пользователя и возвращает его `id`. Ошибки метода («title is null») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `query` | `string` | No | Случайный ключ клиента: возвращается в уведомлении, чтобы клиент сопоставил ответ со своим запросом. Не является идентификатором. |
| `title` | `query` | `string` | Yes | Название шаблона статусов: непустое, максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Пустое — «title is null» (400 без машинного кода). |

### `POST` `/work.addStatusShablonItem`
**Summary**: Добавление статуса в шаблон  
**Operation ID**: `a7aeb983f27742d35c117ea156cdb680`  

Добавляет статус в шаблон статусов (`work_status_shablon_item`) и возвращает его `id`; доступен только собственный шаблон. При `draft`/`done`/`closed` предыдущий элемент с таким же набором флагов в шаблоне заменяется. Ошибки метода («template is null», «title is null», «not found template») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `shablon_id` | `query` | `integer` | Yes | Идентификатор шаблона статусов. Обязателен: пустой или 0 — «template is null»; чужой или несуществующий шаблон — «not found template». |
| `title` | `query` | `string` | Yes | Название статуса в шаблоне: непустое, максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Пустое — «title is null» (400 без машинного кода). |
| `color` | `query` | `string` | No | HEX-цвет, например `#FF8800`. Символ `#` снимается перед записью, поэтому допустимы оба варианта; формат не проверяется, ограничение 10 символов — значение длиннее не отклоняется, но целиком не сохраняется. Значение `0` и пустая строка означают «цвет не задан». |
| `status` | `query` | `string` | No | Жизненный цикл статуса в шаблоне. Любое иное значение или пропуск трактуются как `active` (флаги `draft`/`done`/`closed` при этом сбрасываются). |

### `POST` `/work.addTab`
**Summary**: Добавление вкладки  
**Operation ID**: `7634847240f247a9b28b79c3150958af`  

Создаёт вкладку (`work_tab`) в спейсе или в проекте и возвращает `id` (UUID) новой вкладки. Указывается ровно один из `space_id` / `project_id`. Ошибки метода («incorrect type», «space_id or project_id is null», «only space_id or project_id», «not found ...») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `query` | `string` | No | Название вкладки. Пустая строка или пропуск допустимы — вкладка создаётся без имени; максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. |
| `private` | `query` | `boolean` | No | Личная вкладка (`is_private`): видна и редактируется только создавшему. Не передан или false — общая вкладка. |
| `pin` | `query` | `boolean` | No | Закрепить вкладку (`is_pin` = текущая дата). Не передан или false — `is_pin` остаётся пустым. |
| `settings_lock` | `query` | `boolean` | No | Заблокировать настройку вкладки (`settings_lock`) для остальных участников. Не передан или false — настройки открыты. |
| `type` | `query` | `string` | No | Тип вкладки. Не передан или пуст — `list`. Иное значение — «incorrect type» (400 без машинного кода). |
| `space_id` | `query` | `integer` | No | Идентификатор спейса. Указывается вместо `project_id`; ни одного из них — «space_id or project_id is null», оба сразу — «only space_id or project_id». Нужен доступ к спейсу. |
| `project_id` | `query` | `integer` | No | Идентификатор проекта. Указывается вместо `space_id`; ни одного из них — «space_id or project_id is null», оба сразу — «only space_id or project_id». Нужен доступ к проекту. |

### `POST` `/work.addTag`
**Summary**: Добавление тега  
**Operation ID**: `0938a93be4ef5d0bb4b0de72fa0bd594`  

Создаёт тег (`work_tag`) в проекте или в спейсе и возвращает объект тега. Указывается один из `project_id` / `space_id`, при наличии `project_id` спейс игнорируется. Ошибки метода («title is null», «space_id or project_id is null», «not found work project», «not found work space») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `query` | `string` | No | Случайный ключ клиента: возвращается в уведомлении, чтобы клиент сопоставил ответ со своим запросом. Не является идентификатором. |
| `title` | `query` | `string` | Yes | Название тега: непустое, максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Пустое — «title is null» (400 без машинного кода). |
| `space_id` | `query` | `integer` | No | Идентификатор спейса, в котором создаётся тег. Используется, только если `project_id` не передан; системный спейс недоступен, нужен доступ к спейсу, иначе «not found work space». |
| `project_id` | `query` | `integer` | No | Идентификатор проекта, в котором создаётся тег. Имеет приоритет над `space_id`; проект должен быть доступен, иначе «not found work project». |
| `color_name` | `query` | `string` | No | Имя цвета из палитры (список Figma). В этом методе значение не проверяется: записывается как передано, а при пустом значении берётся случайный ключ палитры. Ограничение 50 символов — значение длиннее не отклоняется, но целиком не сохраняется. |
| `order` | `query` | `number` | No | Позиция сортировки тега. Не передан или 0 — берётся максимум по проекту/спейсу плюс 1, а если тегов нет — 500. |

### `POST` `/work.addWork`
**Operation ID**: `13b9d76be57f8cfc6a05b1064d3373a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `tmp_key` | `query` | `string` | No | Рандомный ключ. Не является идентификатором |
| `project_id` | `query` | `integer` | Yes |  |
| `parent_id` | `query` | `integer` | No |  |
| `content` | `query` | `string` | Yes |  |
| `priority` | `query` | `integer` | No |  |
| `deadline` | `query` | `integer` | No |  |
| `tags` | `query` | Array of `integer` | No |  |
| `users` | `query` | Array of `string` | No |  |
| `status_id` | `query` | `integer` | No |  |
| `files` | `query` | Array of `integer` | No |  |
| `description` | `query` | `string` | No |  |
| `subject_id` | `query` | `integer` | No | Идентификатор темы куда создать сообщение |
| `subject_hash` | `query` | `string` | No | Идентификатор темы куда создать сообщение |
| `tab_id` | `query` | `string` | No |  |
| `order` | `query` | `number` | No | Доступен только при указании tab_id |
| `custom_field` | `query` | `string` | No | [{"id":"95ff86e0-51e0-4239-8d64-11484494c86b","text":"TEXT"},{"id":"3af456c0-df69-4b1d-af9c-bf7be81a25b1","users":[11,12]}] |

### `POST` `/work.addWorkTag`
**Operation ID**: `48b0ab49cee02cb39cd6f49e47035db6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `tags` | `query` | Array of `integer` | Yes |  |

### `PUT` `/work.closePublicWork`
**Summary**: Закрыть доступ к работе внешним пользователям  
**Operation ID**: `64392864b2dc662d794ce74f97d3924c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delCheckList`
**Operation ID**: `370335aa4c06ed2d96aada844d483962`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delProject`
**Operation ID**: `9130780d1c37cf7b564ba7b72b8c9c8a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delSpace`
**Operation ID**: `6ec8055c6f3bc6664ddb8105f824e878`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delStatus`
**Operation ID**: `849c7810fb53fd9addd897ef894b417f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Идентификатор |
| `ids` | `query` | Array of `integer` | No | Идентификаторы |
| `status_id` | `query` | `integer` | No | В какой статус перенести работы если они есть |

### `DELETE` `/work.delTab`
**Operation ID**: `a1c32ff7a38b97026aa9dcb6d6c6fa0f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes |  |

### `DELETE` `/work.delTag`
**Operation ID**: `6a64766526ddaf4eb926fe3e72593d34`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delWork`
**Operation ID**: `c58b2eb97900086210ef010b3bd6d7f8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.delWorkTag`
**Operation ID**: `1cf85aa63daac642a1ac53109fa25434`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `tags` | `query` | Array of `integer` | Yes |  |

### `DELETE` `/work.deleteFollower`
**Operation ID**: `8b2cd87558c7c1cb69ddd71521edf4df`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `user_id` | `query` | `string` | Yes | Suppport hash |

### `DELETE` `/work.deleteProjectUser`
**Operation ID**: `fcf5a0f83cbf5c67acd145dd4da0922e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes | Идентификатор проект |
| `user_id` | `query` | `string` | Yes | Идентификатор пользователя |

### `DELETE` `/work.deleteStatusShablon`
**Operation ID**: `28527204d72a33f8e901ec6c957ebb3c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `DELETE` `/work.deleteStatusShablonItem`
**Operation ID**: `8496384028e9d7da32106b30fad27d79`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `PUT` `/work.editCheckList`
**Summary**: Редактирование пункта чек-листа  
**Operation ID**: `395f7c3464340749f330663b6b484378`  

Меняет текст пункта чек-листа (`work_item_checklist`), назначает или снимает ответственного. Нужен доступ к задаче, которой принадлежит пункт. Ошибки метода («id is null», «content is null», «not found checklist», «not access work») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор пункта чек-листа. Обязателен: пустой или 0 — «id is null»; несуществующий — «not found checklist». |
| `content` | `query` | `string` | No | Пункт чек-листа: максимум 1000 символов — символы после 1000-го молча отбрасываются, пробелы по краям снимаются. Не передан — текст не меняется; передан и пуст после снятия пробелов — «content is null». |
| `user_id` | `query` | `string` | No | UUID нового ответственного. Формат не проверяется: неизвестный `hash` приводит к пустому `user_id`. Не передан — ответственный не меняется. |
| `user_delete` | `query` | `boolean` | No | Снять ответственного. Ветка срабатывает на любое переданное значение, включая `false`: `user_id` пункта обнуляется. |
| `order` | `query` | `number` | No | Позиция сортировки пункта. Не передан или 0 — порядок не меняется. |

### `PUT` `/work.editCheckListStatus`
**Operation ID**: `bb07dd9f8294f2022f25fe50c70cff3d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `finish` | `query` | `boolean` | Yes |  |

### `PUT` `/work.editProject`
**Summary**: Редактирование проекта  
**Operation ID**: `5bf07e8b3b9b2cbf208d83457d7adb28`  

Частично меняет проект (`work_project`): изменяются только переданные поля. Доступ на правах администратора проекта. Ошибки метода («id is null», «avatar not found», «not found project») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор проекта. Обязателен: пустой или 0 — «id is null» (400 без машинного кода); несуществующий или недоступный — «not found project». |
| `title` | `query` | `string` | No | Название проекта, до 24 символов; символы после 24-го молча отбрасываются. Пустое или отсутствующее значение не меняется. |
| `description` | `query` | `string` | No | Описание проекта, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется — запрос завершается 500 вместо 4xx. Не передано — значение не меняется. |
| `avatar_id` | `query` | `string` | No | Устаревшее имя параметра аватара: игнорируется, используется `avatar_hash`. Оставлен для совместимости со старыми клиентами. |
| `avatar_hash` | `query` | `string` | No | UUID аватара проекта. Некорректный UUID трактуется как «не передано» и аватар не проверяется; несуществующий — «avatar not found» (400 без машинного кода). |
| `is_public` | `query` | `boolean` | No | При `true` состав участников пересобирается из доступа спейса и `users` игнорируется; при `false` (или без `is_public`) участники берутся из `users`; если `users` пуст — доступы не меняются. |
| `users` | `query` | Array of `object` | No | Состав участников проекта; читается только когда `is_public` не `true`. Передается строкой с JSON-массивом. Если у элемента все роли false, пользователь получает обычный доступ (`user`). Дубликаты отбрасываются. |

### `PUT` `/work.editSpace`
**Summary**: Редактирование спейса  
**Operation ID**: `e9089347477e92ab9e9fbe9191c7d823`  

Меняет название спейса и/или состав его участников. Доступ только у владельца/администраторов спейса, системный спейс изменить нельзя. Ошибки метода («id is null», «not found work space», «is system space») отдаются 400/без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор спейса. Обязателен: пустой или отсутствующий — ошибка «id is null» (400 без машинного кода). |
| `title` | `body (application/json)` | `string` | No | Название спейса, до 24 символов; символы после 24-го молча отбрасываются. Не передан или `null` — название не меняется. |
| `users` | `body (application/json)` | Array of `object` | No | Полный состав участников: старое состояние доступа удаляется и создаётся заново по переданному списку. Не передан или `null` — состав не меняется. Дубликаты по `hash` отбрасываются, текущий пользователь дописывается владельцем если его нет в списке. |

### `PUT` `/work.editStatus`
**Summary**: Редактирование статуса  
**Operation ID**: `c6c2b39082ded2c68e7274159ebefa5b`  

Меняет название и/или цвет статуса (`work_status`); изменения каскадно применяются к дочерним статусам. Доступ на правах администратора проекта или спейса, которому принадлежит статус. Ошибки метода («id is null», «not found status», «not found project», «not you space») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор статуса. Обязателен: пустой или 0 — «id is null» (400 без машинного кода); несуществующий — «not found status». |
| `title` | `query` | `string` | No | Новое название статуса, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое или отсутствующее значение не меняется; при непустом значении название обновляется и у дочерних статусов. |
| `color_name` | `query` | `string` | No | Имя цвета из палитры темы. В этом методе значение не проверяется: записывается как передано, ограничение по длине — не более 255 символов, значение длиннее целиком не сохраняется. Не передан — цвет не меняется, передана пустая строка — цвет сбрасывается. |

### `PUT` `/work.editStatusShablon`
**Summary**: Редактирование шаблона статусов  
**Operation ID**: `920e125f27b3f3a0b303b38d24396d3f`  

Меняет название шаблона статусов (`work_status_shablon`); доступен только собственный шаблон. Возвращает `id` шаблона. Ошибки метода («id is null», «title is null», «not found template») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор шаблона. Обязателен: пустой или 0 — «id is null»; чужой или несуществующий шаблон — «not found template». |
| `title` | `query` | `string` | Yes | Новое название шаблона статусов: непустое, максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Пустое — «title is null» (400 без машинного кода). |

### `PUT` `/work.editStatusShablonItem`
**Summary**: Редактирование статуса в шаблоне  
**Operation ID**: `361ee866a937e30ba5d28f727e06e6ec`  

Меняет название и/или цвет статуса внутри шаблона (`work_status_shablon_item`); доступен только собственный шаблон. Возвращает `id` элемента. Ошибки метода («id is null», «not found template item») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор элемента шаблона. Обязателен: пустой или 0 — «id is null»; чужой или несуществующий — «not found template item». |
| `title` | `query` | `string` | No | Новое название статуса в шаблоне, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое или отсутствующее значение не меняется. |
| `color` | `query` | `string` | No | HEX-цвет, например `#FF8800`. Значение записывается как передано (символ `#` здесь не снимается), ограничение 10 символов; формат не проверяется. Пустое значение и `0` означают «цвет не менять». |

### `PUT` `/work.editTab`
**Summary**: Редактирование вкладки  
**Operation ID**: `e6ee48a7e780506c6b81fdd18d3dbd8a`  

Меняет название, тип, закрепление и блокировку настроек вкладки (`work_tab`); изменяются только переданные поля. Личную вкладку может менять только её создатель. Ошибки метода («id is null», «incorrect type», «not found tab») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes | UUID вкладки. Некорректный UUID трактуется как «не передано» — «id is null»; несуществующая или чужая личная вкладка — «not found tab». |
| `title` | `query` | `string` | No | Название вкладки. Пустая строка допустима — вкладка переименовывается в пустую; максимум 255 символов — значение длиннее не отклоняется, но целиком не сохраняется. Не передан — название не меняется. |
| `pin` | `query` | `boolean` | No | Закрепить (`true`) или снять закрепление (`false`). Не передан — `is_pin` не меняется. |
| `settings_lock` | `query` | `boolean` | No | Заблокировать (`true`) или разблокировать (`false`) настройку вкладки для остальных участников. Не передан — значение не меняется. |
| `type` | `query` | `string` | No | Тип вкладки. Не передан или пуст — тип не меняется; иное значение — «incorrect type» (400 без машинного кода). |

### `PUT` `/work.editTag`
**Summary**: Редактирование тега  
**Operation ID**: `2243e1ff5cf2e291e03303217c0835d9`  

Меняет название и/или цвет тега (`work_tag`), изменения отражаются в истории связанных задач. Обязателен хотя бы один из `title` / `color_name`, иначе «title or color_name is null». Ошибки метода отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор тега. Обязателен: пустой или 0 — «id is null»; удалённого или недоступного тега — «tag not found» / «not access». |
| `title` | `query` | `string` | No | Новое название тега, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется. Пустое или отсутствующее значение не меняется. |
| `color_name` | `query` | `string` | No | Имя цвета из палитры (список Figma, регистр значим) либо пустая строка. Значение проверяется: неизвестное имя — «not found this color_name» (400 без машинного кода). Пустая строка проверку проходит и означает «цвет не менять». |
| `order` | `query` | `number` | No | Позиция сортировки тега. Не передан или 0 — порядок не меняется. |

### `PUT` `/work.editWork`
**Summary**: Редактирвоание работы  
**Operation ID**: `554a66b4eb9fa26b505c2fe202fd3b72`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `content` | `query` | `string` | No |  |
| `priority` | `query` | `integer` | No |  |
| `deadline` | `query` | `integer` | No |  |
| `tags` | `query` | Array of `integer` | No |  |
| `users` | `query` | Array of `string` | No |  |
| `status_id` | `query` | `integer` | No |  |
| `description` | `query` | `string` | No |  |
| `custom_field` | `query` | `string` | No |  |

### `PUT` `/work.editWorkPriority`
**Operation ID**: `9691a3d2bc4ede503347b200fef5653c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `priority` | `query` | `integer` | Yes |  |

### `PUT` `/work.editWorkStatus`
**Operation ID**: `74567fe6a35c4402f63839599629569e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | Array of `integer` | Yes |  |
| `status_id` | `query` | `integer` | Yes |  |

### `GET` `/work.getAccess`
**Operation ID**: `4dba4633e16420387baa9610fcf39d53`  

Please use only one param

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |

### `GET` `/work.getCheckListId`
**Operation ID**: `df5de053cf23b671d70e399eb8b9c262`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Айди чек листа |

### `GET` `/work.getHideProjectArchive`
**Operation ID**: `27343ebcd7803fabb043efcb89448be1`  

### `GET` `/work.getList` *(DEPRECATED)*
**Summary**: List all Space + Project  
**Operation ID**: `d8440ca67d233c11361e9f2d3915b3b6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `archive` | `query` | `boolean` | No | Только архивные проекты |

### `GET` `/work.getListLittle`
**Summary**: List all Space + Project basic  
**Operation ID**: `61936289e6e5fefcf3bd3e279dbba45e`  

### `GET` `/work.getProject`
**Summary**: List all Project  
**Operation ID**: `b6ab0858908fa0995c538de96447cc31`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `tab_id` | `query` | `integer` | No |  |

### `GET` `/work.getProjectField`
**Summary**: Получение списка Custom полей в проекте  
**Operation ID**: `c752f5f9f6dffeb7b440f228f45a7109`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes |  |

### `GET` `/work.getProjectId` *(DEPRECATED)*
**Operation ID**: `3e9db7926a04a0bb23afac58a1a59639`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `tab_id` | `query` | `integer` | No |  |

### `GET` `/work.getSettings`
**Operation ID**: `45af6614cff52370e6072ab1e6b1da65`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |
| `subject_tab_id` | `query` | `integer` | No | Настройки от таба в чате |
| `space_tab_id` | `query` | `string` | No | Настройки от таба в спейсе/проекте |
| `menu_id` | `query` | `string` | No | Настройки от меню |
| `to_me_todo` | `query` | `boolean` | No | Настройки раздела Assigned to me таб Todo |
| `to_me_done` | `query` | `boolean` | No | Настройки раздела Assigned to me таб Done |

### `GET` `/work.getSpace`
**Summary**: List all Space  
**Operation ID**: `14354464fb388e2a4cab019d3aeed76b`  

### `GET` `/work.getSpaceId` *(DEPRECATED)*
**Operation ID**: `e6bdf8c3c4a4149f34f69a1797bc0762`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `GET` `/work.getStatus`
**Summary**: Status list  
**Operation ID**: `962c1a3202d7c4de24f26791189e7347`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No |  |
| `space_id` | `query` | `integer` | No |  |

### `GET` `/work.getStatusShablon`
**Summary**: Status shablon list  
**Operation ID**: `cb05dab1055c38bc5915b48c45d4b787`  

### `GET` `/work.getTag`
**Summary**: Tags list  
**Operation ID**: `05aecfa8dca973eaf6b42842ccf9dde2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |

### `GET` `/work.getWorkAssigned`
**Operation ID**: `dfeec35f3c852bcbf721dd64103bdabc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `status_id` | `query` | `integer` | No |  |
| `filter_priority` | `query` | `integer` | No |  |
| `filter_deadline` | `query` | `integer` | No |  |
| `filter_tag` | `query` | Array of `integer` | No |  |
| `filter_content` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `sort_type` | `query` | `string` | No |  |
| `type` | `query` | `string` | Yes |  |

### `GET` `/work.getWorkId` *(DEPRECATED)*
**Operation ID**: `f7ac56f5e831aaa7b41cbf5fcbd58d0a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Идентификатор работы |
| `tab_id` | `query` | `string` | No | Идентификатор таба |
| `link` | `query` | `integer` | No | Короткий идентификатор работы (Yfg64d) |

### `GET` `/work.getWorks` *(DEPRECATED)*
**Operation ID**: `a293ee9bfe40087e4dd16ee69b45d09f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No |  |
| `space_id` | `query` | `integer` | No |  |
| `work_id` | `query` | `integer` | No | Work ID (will return subtasks) |
| `work_tab_id` | `query` | `string` | No |  |
| `status_id` | `query` | Array of `integer` | No |  |
| `filter_priority` | `query` | `integer` | No |  |
| `filter_deadline` | `query` | `integer` | No |  |
| `filter_user` | `query` | Array of `string` | No |  |
| `filter_tag` | `query` | Array of `integer` | No |  |
| `filter_content` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No | Sort field |
| `sort_type` | `query` | `string` | No | Sorting order |
| `view_child` | `query` | `boolean` | No | for parameter only project_id |
| `view_closed` | `query` | `boolean` | No |  |
| `my_created` | `query` | `boolean` | No | return only my created work |
| `my_assigned` | `query` | `boolean` | No | return only my work |
| `my_collab` | `query` | `boolean` | No | return only my work and other user |
| `my_unread` | `query` | `boolean` | No | return only onread comments |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `in_archive` | `query` | `boolean` | No | return only archive work |
| `is_delete` | `query` | `boolean` | No | Добавить в вывод только удаленные |

### `GET` `/work.getWorskAssignedToMe`
**Operation ID**: `ce0a1146a0d591a303d84990e52a0b8f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `string` | Yes |  |
| `filter_status` | `query` | `integer` | No |  |
| `filter_priority` | `query` | `integer` | No |  |
| `filter_deadline` | `query` | `integer` | No |  |
| `filter_tag` | `query` | Array of `integer` | No |  |
| `filter_content` | `query` | `string` | No |  |
| `sort_field` | `query` | `string` | No |  |
| `sort_type` | `query` | `string` | No |  |

### `PUT` `/work.moveWork`
**Operation ID**: `a30f1a215114d90aa1018443e0380ecd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `project_id` | `query` | `integer` | Yes |  |
| `status_id` | `query` | `integer` | Yes |  |

### `PUT` `/work.openPublicWork`
**Summary**: Открыть доступ к работе внешним пользователям  
**Operation ID**: `8e408650d58280c7da3043e1e6e30625`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `POST` `/work.outUserProject`
**Operation ID**: `e29a5a7591ded9cf7e5da0d68f851614`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `PUT` `/work.saveStatus`
**Summary**: Preserve the order of statuses  
**Operation ID**: `eea2a01da9fc7372fa7b4f75bd0542bb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `draft` | `query` | `integer` | No |  |
| `active` | `query` | Array of `integer` | Yes |  |
| `done` | `query` | Array of `integer` | No |  |
| `closed` | `query` | `integer` | Yes |  |

### `PUT` `/work.saveStatusShablonItem`
**Summary**: Preserve the order of statuses  
**Operation ID**: `db5f734951c7e09f9954ece6718f8711`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `draft` | `query` | `integer` | No |  |
| `active` | `query` | Array of `integer` | No |  |
| `done` | `query` | `integer` | No |  |
| `closed` | `query` | `integer` | Yes |  |

### `PUT` `/work.setExitSpace`
**Operation ID**: `e1aadb54da763b928219ddd64d077c4f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `PUT` `/work.setOrder`
**Summary**: Изменить порядок работы  
**Operation ID**: `0d4726afbacc11cb1250df13fc086d99`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `work_id` | `query` | `integer` | Yes | Идентификатор |
| `tab_id` | `query` | `string` | No | Наименование |
| `order` | `query` | `number` | Yes |  |

### `PUT` `/work.setOrderTab`
**Summary**: Изменить порядок таба  
**Operation ID**: `2bc639d694ccbd0cba57fe0d8f3fdc93`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes | Идентификатор |
| `order` | `query` | `number` | Yes |  |

### `PUT` `/work.setPosition`
**Operation ID**: `201ecf6a1546ea74228adab7b2fb5ccb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `push_id` | `query` | `integer` | Yes | Relocatable work |
| `replace_id` | `query` | `integer` | No | Replaceable work |

### `PUT` `/work.setPositionToMe`
**Operation ID**: `757bc712ad010a50c1d2b48446e6fe24`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `push_id` | `query` | `integer` | Yes |  |
| `replace_id` | `query` | `integer` | No |  |

### `PUT` `/work.setProjectField`
**Summary**: Редактирование Custom поля в проекте  
**Operation ID**: `9e982edbe6b525b2701e2e7c0d52ec49`  

Меняет настройки custom-поля проекта (`work_project_field`): изменяются только переданные поля. Нужен доступ к проекту, архивный проект недоступен. Ошибки метода («id is null», «not found field», «Not found project», «project in archive») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes | UUID custom-поля (`work_project_field.id`). Формат не проверяется; несуществующее поле — «not found field». |
| `title` | `query` | `string` | No | Название custom-поля, максимум 255 символов; значение длиннее не отклоняется, но целиком не сохраняется. Не передан — название не меняется. |
| `is_required` | `query` | `boolean` | No | Обязательность поля при заведении задачи. Не передан — значение не меняется. |
| `is_multiple` | `query` | `boolean` | No | Множественность значения поля. Не передан — значение не меняется. |
| `range_min` | `query` | `number` | No | Нижняя граница диапазона (для типов `RANGE`, `PROGRESS_*`, `MONEY`). Формат числа не проверяется, `range_min`/`range_max` между собой не сверяются. Не передан — значение не меняется. |
| `range_max` | `query` | `number` | No | Верхняя граница диапазона. Не передан — значение не меняется. |
| `money_code` | `query` | `string` | No | Код валюты ISO-4217, например `RUB`. Значение приводится к верхнему регистру, формат не проверяется, ограничение 10 символов — значение длиннее не отклоняется, но целиком не сохраняется. Не передан — значение не меняется. |

### `PUT` `/work.setSettings`
**Operation ID**: `a586f89a5ca7d0dcb707787a163602f8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |
| `subject_tab_id` | `query` | `integer` | No | Настройки от таба в чате |
| `space_tab_id` | `query` | `string` | No | Настройки от таба в спейсе/проекте |
| `menu_id` | `query` | `string` | No | Настройки от меню |
| `subject_tab_all` | `query` | `boolean` | No | Replace all tab (only for subject_tab_id) |
| `to_me_todo` | `query` | `boolean` | No | Настройки раздела Assigned to me таб Todo |
| `to_me_done` | `query` | `boolean` | No | Настройки раздела Assigned to me таб Done |
| `settings` | `query` | `string` | No | all parameters are optional (example type_view: uncollapsed,separately,collapsed) |
| `filters` | `query` | `string` | No | all parameters are optional |
| `my_tasks` | `query` | `string` | No | all parameters are optional |
| `custom` | `query` | `string` | No |  |
| `board` | `query` | `boolean` | No |  |
| `sort` | `query` | `string` | No |  |
| `sort_status` | `query` | `string` | No |  |
| `executor` | `query` | `string` | No |  |
| `group` | `query` | `string` | No |  |
| `order` | `query` | Array of `integer` | No |  |
| `open_tab` | `query` | `string` | No |  |
| `column_order` | `query` | `string` | No |  |

### `PUT` `/work.setSpaceCollapse`
**Operation ID**: `4cc847a06810bef32eb830c9ba0d629d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `enable` | `query` | `boolean` | Yes |  |

### `PUT` `/work.setTime`
**Summary**: Проставить время начала-окончания работы  
**Operation ID**: `318a2f53be9f5ef9fbda2b47b1d867d8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификатор работы |
| `date_start` | `query` | `integer` | No | timestamp даты начала |
| `date_start_time` | `query` | `boolean` | No | Проставлять время начала |
| `date_end` | `query` | `integer` | No | timestamp даты конца |
| `date_end_time` | `query` | `boolean` | No | Проставлять время конца |

### `PUT` `/work.setWorkArchive`
**Summary**: Отправить работу в архив  
**Operation ID**: `c28ec93918186a0cc999f10c7dc64f21`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификтаор работы |

### `PUT` `/work.setWorkUnArchive`
**Summary**: Достать работу из архива  
**Operation ID**: `4aa6c22f2438c44265c0d111578e2f49`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes | Идентификтаор работы |

### `PUT` `/work.switchHideProjectArchive`
**Operation ID**: `76a0861d0238b04964372d3ae444a432`  

### `PUT` `/work.switchProjectArchive`
**Operation ID**: `cea12043cc4d3188d3a7d5cb4c362e42`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |

### `GET` `/work/event`
**Summary**: Список всех событий  
**Operation ID**: `6fb710fa6a550a1e96f0f63d3933abc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/work/event/group`
**Summary**: Список событий с группировкой по работе  
**Operation ID**: `29208a22cbcc72ea4ff89759902d6c27`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `type` | `query` | `string` | No |  |
| `filter_executor` | `query` | `boolean` | No |  |
| `filter_mention` | `query` | `boolean` | No |  |
| `filter_unread` | `query` | `boolean` | No |  |
| `filter_read` | `query` | `boolean` | No |  |

### `GET` `/work/event/group/count`
**Summary**: Каунтер событий по группе  
**Operation ID**: `5da6cceb67f37a76b73bcfcb7f09c48f`  

### `POST` `/work/event/group/work/delete`
**Summary**: Поставить метку удалено для всего  
**Operation ID**: `187b6f77a3464505be0f70ae4acf7d74`  

### `GET` `/work/event/group/work/{id}`
**Summary**: Последнее событие по работе  
**Operation ID**: `dcc855cd7d8adf37e149a6bf81ff88a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `ea3b3c72073cf80ff5a7f71b5d7a92b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `065d3c3432b962187970a47cc122161f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `GET` `/work/event/group/work/{id}/list`
**Summary**: Список истории действий  
**Operation ID**: `a00f8f2ed51483546068a343925f8baf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/read`
**Summary**: Снять метку прочитано  
**Operation ID**: `4765e30bfd5d9711b4dfa1d3464b69e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/read`
**Summary**: Поставить метку прочитано  
**Operation ID**: `a3c22502df39f8ccb767031edc24d4a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/snooze`
**Summary**: Снять метку отложено  
**Operation ID**: `6ad4ecbd53e0b49a08b032693f69deeb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/snooze`
**Summary**: Поставить метку отложено  
**Operation ID**: `2e7fee68dc467f8de5aefefaa957c226`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `value` | `query` | `integer` | No | timestamp |

### `GET` `/work/event/setting`
**Summary**: Список настроек  
**Operation ID**: `611d7514032bae2de91e850189e7f3b3`  

### `DELETE` `/work/event/setting/subscription`
**Summary**: Удалить подписку  
**Operation ID**: `be56d39cd90b678db39e31e7727d55be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |

### `PUT` `/work/event/setting/subscription`
**Summary**: Добавить подписку  
**Operation ID**: `27342a7ef5ee3988ea8dce54a595302a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |

### `PUT` `/work/item/deadline`
**Summary**: Заменить срок выполнения  
**Operation ID**: `09c626abf6c05c52edfee93225e1e156`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `deadline` | `query` | `number` | Yes | Срок выполнения |

### `DELETE` `/work/item/delete`
**Summary**: Массовое удаление  
**Operation ID**: `c083cd306152f715d421634514ea9d3a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |

### `DELETE` `/work/item/executor`
**Summary**: Удалить исполнителей  
**Operation ID**: `7f3ee43358d5c34f715f46e4a8a0186f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |

### `POST` `/work/item/executor`
**Summary**: Добавить исполнителей  
**Operation ID**: `4b86b45d23c9ff727ef4968b7bfcf568`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |

### `DELETE` `/work/item/follower`
**Summary**: Удалить фолловеров  
**Operation ID**: `f046ca3056d32c1a22cf804585b83b91`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |

### `POST` `/work/item/follower`
**Summary**: Добавить фолловеров  
**Operation ID**: `e7492037d04f1078f779a9875f8395a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |

### `PUT` `/work/item/priority`
**Summary**: Заменить срок выполнения  
**Operation ID**: `f6dbd1eac6f40a7c96e9a4d9d43836de`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `priority` | `query` | `number` | Yes | Приоритет |

### `PUT` `/work/item/restore`
**Summary**: Массовое восстановление удаленных  
**Operation ID**: `07c5872451992f4169a1e6dd91d13d86`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |

### `PUT` `/work/item/status`
**Summary**: Заменить статусы  
**Operation ID**: `bcc4580e4356b697863b869592393a6d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `status` | `query` | `number` | Yes | Статус работ |

### `DELETE` `/work/item/tag`
**Summary**: Удалить теги  
**Operation ID**: `6d66637e5e09fae66982ae38e4925422`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `tags` | `query` | Array of `integer` | Yes | Список тегов |

### `POST` `/work/item/tag`
**Summary**: Добавить теги  
**Operation ID**: `449d45a11e06902e633944317d5f0088`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `tags` | `query` | Array of `integer` | Yes | Список тегов |

### `GET` `/work/list`
**Summary**: Список спейсов и их проектов  
**Operation ID**: `40714d57b6c070152562a3ebd5be7cb6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `archive` | `query` | `boolean` | No | Только архивные проекты(по умолчанию активные) |

### `PUT` `/work/order/subtask`
**Summary**: Изменить порядок подработы  
**Operation ID**: `ca258187720cff956d0683d78f4270d9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `work_id` | `query` | `integer` | Yes | Идентификатор |
| `order` | `query` | `number` | Yes |  |

### `GET` `/work/project/{id}`
**Summary**: Информация о проекте  
**Operation ID**: `f2ff6fa3916dfcfe913e3111b244a856`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |

### `PUT` `/work/project/{id}/access/user/{user_hash}`
**Summary**: Изменение прав пользователя в проекта  
**Operation ID**: `3743c33e31e276f764174e130dd477ee`  

При таком редактировании проект перейдет в приватный

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `user_hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `type` | `query` | `Ref: Types-Work-Project-Access-Type` | Yes | Тип доступа WorkProjectAccessType |

### `DELETE` `/work/project/{id}/avatar`
**Summary**: Удаление аватарки проекта  
**Operation ID**: `1acdd51fbe65429a2900dbcfaa043aef`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |

### `POST` `/work/project/{id}/copy`
**Summary**: Копирование проекта  
**Operation ID**: `e6f21d653efed817a1cee4bef78c79fa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `access` | `query` | `boolean` | No | Доступы |
| `field` | `query` | `boolean` | No | Дополнительные поля |
| `tag` | `query` | `boolean` | No | Теги |
| `tab` | `query` | `boolean` | No | Табы/Вкладки |
| `status` | `query` | `boolean` | No | Статусы |
| `setting` | `query` | `boolean` | No | Настройки проекта/табов проекта |

### `GET` `/work/project/{id}/export`
**Summary**: Выгрузить все работы в файл  
**Operation ID**: `d1035e3feebd536f93be7fb5f6e37378`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |

### `PUT` `/work/project/{id}/order`
**Summary**: Изменить порядок сортировки project  
**Operation ID**: `eff177792514a13005555e222a5f6e8d`  

У каждого пользователя своя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `order` | `query` | `number` | Yes | Порядковый номер |

### `GET` `/work/project/{id}/users/allow_invite`
**Summary**: Кого можно добавить в проект  
**Operation ID**: `2c7c4b26db96f467cc2a484b9374cc7d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 30 |

### `GET` `/work/space/{id}`
**Summary**: Информация о спейсе  
**Operation ID**: `f5d71b18a23b1a7bb3dcdd24645d1a1b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор спейсы |

### `PUT` `/work/space/{id}/order`
**Summary**: Изменить порядок сортировки space  
**Operation ID**: `7a85246410834db96e4c505d5d937f47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор спейса |
| `order` | `query` | `number` | Yes | Порядковый номер |

### `POST` `/work/status`
**Summary**: Добавление статусов  
**Operation ID**: `2dab5344c6bbb69136dfe3de3bd7c4be`  

Пакетно добавляет статусы (`work_status`) в проект или в спейс и возвращает список созданных записей. Указывается ровно один из `project_id` / `space_id`. Особенность: `WORK_0007` (уже есть единственный `draft` или `closed` статус) не является HTTP-ошибкой — он возвращается внутри 200 в поле `response` соответствующего элемента, поэтому в блоке 400 его нет.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No | Идентификатор проекта, в который добавляются статусы. Указывается вместо `space_id` (оба сразу — `WORK_0004`, ни одного — `WORK_0003`); проект должен быть доступен на правах администратора, иначе `WORK_0005`. |
| `space_id` | `query` | `integer` | No | Идентификатор спейса, в который добавляются статусы (системный спейс недоступен). Указывается вместо `project_id`; нужен доступ на правах администратора спейса, иначе `WORK_0006`. |
| `status` | `query` | `string` | Yes | Список добавляемых статусов: JSON-массив. Каждый элемент: `title` — название, непустое, максимум 255 символов на каждое имя (значение длиннее не отклоняется, но целиком не сохраняется), пустое — `WORK_0008`; `status` — одно из `draft`, `active`, `done`, `closed`, иначе `WORK_0009`; `position` — порядок сортировки; `tmp_key` — случайный ключ клиента; `color` — имя цвета из палитры, при пустом значении берётся случайный цвет темы. |

### `PUT` `/work/status`
**Summary**: Редактирование статусов  
**Operation ID**: `f82aa0ef82d467b1debe27d1bcbaaf4e`  

Пакетно редактирует статусы (`work_status`) по элементам списка: название, цвет, порядок и жизненный цикл. Последний единственный статус в состоянии `active` или `closed` снять нельзя — `WORK_0021`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `status` | `query` | `string` | Yes | Список редактируемых статусов: JSON-массив, обязателен — пусто или нераспарсимый JSON даёт `WORK_0014`. Каждый элемент: `id` — идентификатор статуса, обязателен, иначе `WORK_0017`; `title` — название, непустое, максимум 255 символов на каждое имя (значение длиннее не отклоняется, но целиком не сохраняется), пустое — `WORK_0015`; `status` — одно из `draft`, `active`, `done`, `closed`, иначе `WORK_0016`; `position` — порядок сортировки; `tmp_key` — случайный ключ клиента; `color` — имя цвета из палитры. |

### `GET` `/work/tab`
**Summary**: Список табов  
**Operation ID**: `05fd1363e53a4bc43f9c5aade7aeea76`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |

### `GET` `/work/work/link`
**Summary**: Информация о работе по линку  
**Operation ID**: `03f53e34fc325025680cf66751e1da61`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `query` | `string` | Yes | Идентификатор работы |
| `tab_id` | `query` | `string` | No | Идентификатор таба |

### `GET` `/work/work/{id}`
**Summary**: Информация о работе  
**Operation ID**: `270ffe1d30e4dd9e9bf515896ecaaecd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор работы |
| `tab_id` | `query` | `string` | No | Идентификатор таба |

### `GET` `/work/works`
**Summary**: Список работ  
**Operation ID**: `9a37ca42965e3aa164d5cfcae5aa2a97`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No |  |
| `space_id` | `query` | `integer` | No |  |
| `work_id` | `query` | `integer` | No | Work ID (will return subtasks) |
| `work_tab_id` | `query` | `string` | No |  |
| `status_id` | `query` | Array of `integer` | No |  |
| `filter_priority` | `query` | `integer` | No |  |
| `filter_deadline` | `query` | `integer` | No |  |
| `filter_user` | `query` | Array of `string` | No |  |
| `filter_tag` | `query` | Array of `integer` | No |  |
| `filter_content` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No | Sort field |
| `sort_type` | `query` | `string` | No | Sorting order |
| `view_child` | `query` | `boolean` | No | for parameter only project_id |
| `view_closed` | `query` | `boolean` | No |  |
| `my_created` | `query` | `boolean` | No | return only my created work |
| `my_assigned` | `query` | `boolean` | No | return only my work |
| `my_collab` | `query` | `boolean` | No | return only my work and other user |
| `my_unread` | `query` | `boolean` | No | return only onread comments |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `in_archive` | `query` | `boolean` | No | return only archive work |
| `is_delete` | `query` | `boolean` | No | Добавить в вывод только удаленные |

### `DELETE` `/work/{id}/file/{hash}`
**Summary**: Удалить файл у работы  
**Operation ID**: `aa9df130e701283241dfe8ba5ffef801`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `hash` | `path` | `string` | Yes |  |

### `POST` `/work/{id}/file/{hash}`
**Summary**: Добавить файл к работе  
**Operation ID**: `7f597cd68f723670c821df1e3d644a47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `hash` | `path` | `string` | Yes |  |

---

<a id="tag-worktest"></a>
## Tag: WorkTest

### `POST` `/workTest.create` *(DEPRECATED)*
**Summary**: Создать публичную|приватную ссылку на проект (Может вызвать администратор проекта)  
**Operation ID**: `8678535dad885b7625510ddbe62f5d9d`  

**Публичная ссылка:**<br> Позволяет создать 1 ссылку без указания доп параметров(содержит только дату действия и описание).<br> По данной ссылке может пройти любой пользователь и выполнить регистрацию для получения приватной ссылки на прохождение теста. <br><br> **Приватная ссылка:**<br> Позволяет создать 1 именную(приватную) ссылку которая привязана к конкретному пользователю(Содержит дату действия, описание, фио и остальные данные).<br> По данной ссылке должен проходить только ток кто будет проходить данный тест.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes | Идентификатор проекта, к которому привязывается ссылка. Обязателен: не передан — «not found project»; нет доступа — «Not found project»; архивный проект — «project in archive». |
| `is_public` | `query` | `boolean` | No | Тип ссылки. При `true` (значение по умолчанию) создаётся публичная ссылка без данных кандидата, и кандидат должен зарегистрироваться отдельным методом. При `false` создаётся именная приватная ссылка, тогда обязательны `name` и `surname`. |
| `name` | `query` | `string` | No | Имя кандидата. Только при `is_public=false`, обязательно — иначе «not found name». Не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. |
| `surname` | `query` | `string` | No | Фамилия кандидата. Только при `is_public=false`, обязательно — иначе «not found surname». Не более 500 символов; значение длиннее не отклоняется, но целиком не сохраняется. |
| `email` | `query` | `string` | No | Почта кандидата. Только при `is_public=false`, можно не указывать. Формат не проверяется — можно передать произвольную строку; не более 255 символов, значение длиннее не отклоняется, но целиком не сохраняется. |
| `send_email` | `query` | `boolean` | No | Отправить приглашение на `email`. Только при `is_public=false` и непустом `email`. |
| `phone` | `query` | `string` | No | Телефон кандидата. Только при `is_public=false`, можно не указывать. Значение нормализуется: остаются только цифры, одиночный `8` в начале заменяется на `7`; не более 60 символов, значение длиннее не отклоняется, но целиком не сохраняется. |
| `send_sms` | `query` | `boolean` | No | Отправить приглашение по SMS. Только при `is_public=false` и непустых `email` и `phone`. |
| `description` | `query` | `string` | No | Описание для клиента при переходе по ссылке. При `is_public=false` к нему дополнительно дописываются `email`, `phone` и сама ссылка. Не передан — пустая строка. |
| `files` | `query` | Array of `integer` | No | Идентификаторы прикреплённых файлов. Только при `is_public=false`; дубликаты отбрасываются. |

### `GET` `/workTest.get` *(DEPRECATED)*
**Summary**: Список hash ссылок  
**Operation ID**: `a3cd0c8e48e2a7b7b15634eca47573a5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/workTest.getStage` *(DEPRECATED)*
**Summary**: Просмотр стадий ответа бота  
**Operation ID**: `628abf9065eb788944429929d5050caf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes |  |

### `POST` `/workTest.registration` *(DEPRECATED)*
**Summary**: Регистрация для выполнения работы (Вызываем если ссылка публичная)  
**Operation ID**: `8bb76e007afd2766bf95a4a64af9b5d3`  

Данный метод должен вызывать ТОЛЬКО пользователь который хочет создать новое тестирование по публичной ссылке

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `integer` | Yes | hash из ссылки |
| `name` | `query` | `string` | Yes | Имя |
| `surname` | `query` | `string` | Yes | Фамилия |
| `email` | `query` | `string` | No | Почта |
| `send_email` | `query` | `boolean` | No | Отправить приглашение на E-mail |
| `phone` | `query` | `string` | No | Телефон |
| `send_sms` | `query` | `boolean` | No | Отправить приглашение по SMS |
| `responsible_id` | `query` | `integer` | No | Ответственный за выполнение тестирования (по умолчанию — создатель теста) |
| `attachments` | `query` | Array of `string` | No |  |

### `GET` `/workTest.uploadUrl` *(DEPRECATED)*
**Summary**: Получение уникального URL для загрузки файла  
**Operation ID**: `50590bb62c99051238e0cd77b1d0d913`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes |  |

### `GET` `/workTest.view`
**Summary**: Просмотр работы (Для соискателя)  
**Operation ID**: `8c59557cc978eb43d75bb56bac0eebfc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes |  |

### `POST` `/workTest.workAddFile`
**Summary**: Добавление файлов в работу  
**Operation ID**: `31afcedd548f6ca670180b70bd0a9f9c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `body (multipart/form-data)` | `string` | No |  |
| `files[]` | `body (multipart/form-data)` | Array of `string` | No |  |

### `POST` `/workTest.workAddMessage` *(DEPRECATED)*
**Summary**: Добавление комментария  
**Operation ID**: `ed2386b2426f4c54c16a0d46b20dcdd4`  

Добавляет комментарий к задаче теста по приватной ссылке: комментарий попадает в тред задачи и уведомляет участников. Ошибки метода («hash is null», «content and attachments in null», «not found hash», «not found work») отдаются 400 без машинного `errCode`.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes | Короткий код приватной ссылки — 12 строчных латинских букв, а не UUID; формат не проверяется, не более 25 символов, значение длиннее не отклоняется, но целиком не сохраняется. Обязателен: не передан — «hash is null»; неизвестный или просроченный — «not found hash». |
| `content` | `query` | `string` | Yes | Текст комментария. Ограничений по длине нет. Ошибка «content and attachments in null» возникает только когда не переданы оба параметра — `content` и `attachments`; пустая строка допустима. |
| `attachments` | `query` | Array of `string` | No | UUID прикреплённых файлов. Элементы, не являющиеся корректным UUID, молча отбрасываются; если не осталось ни одного валидного — параметр считается не переданным. |

### `PUT` `/workTest.workSetFinishGit`
**Summary**: Завершение работы  
**Operation ID**: `c4a95307bef777baf77e06da826b11ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No |  |

---

<a id="tag-work-event"></a>
## Tag: Work_Event

### `GET` `/work/event`
**Summary**: Список всех событий  
**Operation ID**: `6fb710fa6a550a1e96f0f63d3933abc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |

### `GET` `/work/event/group`
**Summary**: Список событий с группировкой по работе  
**Operation ID**: `29208a22cbcc72ea4ff89759902d6c27`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `type` | `query` | `string` | No |  |
| `filter_executor` | `query` | `boolean` | No |  |
| `filter_mention` | `query` | `boolean` | No |  |
| `filter_unread` | `query` | `boolean` | No |  |
| `filter_read` | `query` | `boolean` | No |  |

### `GET` `/work/event/group/count`
**Summary**: Каунтер событий по группе  
**Operation ID**: `5da6cceb67f37a76b73bcfcb7f09c48f`  

### `POST` `/work/event/group/work/delete`
**Summary**: Поставить метку удалено для всего  
**Operation ID**: `187b6f77a3464505be0f70ae4acf7d74`  

### `GET` `/work/event/group/work/{id}`
**Summary**: Последнее событие по работе  
**Operation ID**: `dcc855cd7d8adf37e149a6bf81ff88a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `ea3b3c72073cf80ff5a7f71b5d7a92b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `065d3c3432b962187970a47cc122161f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `GET` `/work/event/group/work/{id}/list`
**Summary**: Список истории действий  
**Operation ID**: `a00f8f2ed51483546068a343925f8baf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/read`
**Summary**: Снять метку прочитано  
**Operation ID**: `4765e30bfd5d9711b4dfa1d3464b69e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/read`
**Summary**: Поставить метку прочитано  
**Operation ID**: `a3c22502df39f8ccb767031edc24d4a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `DELETE` `/work/event/group/work/{id}/snooze`
**Summary**: Снять метку отложено  
**Operation ID**: `6ad4ecbd53e0b49a08b032693f69deeb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |

### `POST` `/work/event/group/work/{id}/snooze`
**Summary**: Поставить метку отложено  
**Operation ID**: `2e7fee68dc467f8de5aefefaa957c226`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `value` | `query` | `integer` | No | timestamp |

### `GET` `/work/event/setting`
**Summary**: Список настроек  
**Operation ID**: `611d7514032bae2de91e850189e7f3b3`  

### `DELETE` `/work/event/setting/subscription`
**Summary**: Удалить подписку  
**Operation ID**: `be56d39cd90b678db39e31e7727d55be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |

### `PUT` `/work/event/setting/subscription`
**Summary**: Добавить подписку  
**Operation ID**: `27342a7ef5ee3988ea8dce54a595302a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |

---

<a id="tag-work-user"></a>
## Tag: Work_User

### `GET` `/work/project/{id}/users/allow_invite`
**Summary**: Кого можно добавить в проект  
**Operation ID**: `2c7c4b26db96f467cc2a484b9374cc7d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 30 |

---

<a id="tag-assistant-internal"></a>
## Tag: assistant-internal

### `POST` `/internal/assistant/notify`
**Summary**: Событие ассиста в каналы ev:{hash} получателей  
**Operation ID**: `58d1ebabe9f1ccad30d5e47d848e5064`  

Событие ассиста в персональные каналы получателей — доставляется как обычное событие платформы, без отдельного транспорта на стороне ассиста.

---
