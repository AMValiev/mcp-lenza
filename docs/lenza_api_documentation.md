# Lenza Api Documentation

**Base URL**: `https://api.lenzaos.com`  
**Version**: 1.0.0  

## Overview
<details>
<summary markdown='span'>**Example of server response**</summary>

The response always comes in JSON format.<br>

**Example:**<br><br>
``` {"response": "text"} ```<br><br>
``` {"response": 1} ```<br><br>
``` {"response": true} ```<br><br>
``` {"response": {"id": 1, "other": "other"} } ```<br><br>
``` {"response": [{"id": 1, "other": "other 1"}, {"id": 2, "other": "other 2"}] } ```<br><br>
``` {"errCode": 0, "errMsg": "text"} ```

</details>
---

## Table of Contents
- [Activity (2 endpoints)](#tag-activity)
- [Arena (21 endpoints)](#tag-arena)
- [Arena_Banner (2 endpoints)](#tag-arena-banner)
- [Arena_Invite (5 endpoints)](#tag-arena-invite)
- [Arena_Notification (1 endpoints)](#tag-arena-notification)
- [Arena_Role (12 endpoints)](#tag-arena-role)
- [Arena_Section (4 endpoints)](#tag-arena-section)
- [Arena_User (10 endpoints)](#tag-arena-user)
- [Auth (3 endpoints)](#tag-auth)
- [Biz (7 endpoints)](#tag-biz)
- [Bookmark (9 endpoints)](#tag-bookmark)
- [Chat (102 endpoints)](#tag-chat)
- [Chat_Draft (4 endpoints)](#tag-chat-draft)
- [Chat_Get (13 endpoints)](#tag-chat-get)
- [Chat_Settings (9 endpoints)](#tag-chat-settings)
- [Chat_Tag (6 endpoints)](#tag-chat-tag)
- [Chat_User (6 endpoints)](#tag-chat-user)
- [Company (52 endpoints)](#tag-company)
- [Company_Invite (5 endpoints)](#tag-company-invite)
- [Company_Settings (16 endpoints)](#tag-company-settings)
- [Company_User (9 endpoints)](#tag-company-user)
- [File (4 endpoints)](#tag-file)
- [Folder (4 endpoints)](#tag-folder)
- [Gif (3 endpoints)](#tag-gif)
- [Integration (14 endpoints)](#tag-integration)
- [Integration_Install (4 endpoints)](#tag-integration-install)
- [Integration_Webhook (5 endpoints)](#tag-integration-webhook)
- [Link (3 endpoints)](#tag-link)
- [Location (2 endpoints)](#tag-location)
- [Login (27 endpoints)](#tag-login)
- [Login_Auth (3 endpoints)](#tag-login-auth)
- [Login_Bridge (5 endpoints)](#tag-login-bridge)
- [Login_Code (2 endpoints)](#tag-login-code)
- [Login_Company (3 endpoints)](#tag-login-company)
- [Login_Invite (7 endpoints)](#tag-login-invite)
- [Login_User (1 endpoints)](#tag-login-user)
- [Message (38 endpoints)](#tag-message)
- [Message_Scheduled (5 endpoints)](#tag-message-scheduled)
- [Moderation (1 endpoints)](#tag-moderation)
- [Notice (6 endpoints)](#tag-notice)
- [Pay (31 endpoints)](#tag-pay)
- [Pay_Company (18 endpoints)](#tag-pay-company)
- [Pay_User (12 endpoints)](#tag-pay-user)
- [Profile (86 endpoints)](#tag-profile)
- [Profile_Settings (7 endpoints)](#tag-profile-settings)
- [Push (4 endpoints)](#tag-push)
- [Search (2 endpoints)](#tag-search)
- [Section (9 endpoints)](#tag-section)
- [Sso (9 endpoints)](#tag-sso)
- [Sticker (13 endpoints)](#tag-sticker)
- [Storage (18 endpoints)](#tag-storage)
- [Sync (10 endpoints)](#tag-sync)
- [System (19 endpoints)](#tag-system)
- [System_Bridge (14 endpoints)](#tag-system-bridge)
- [System_Videorooms (2 endpoints)](#tag-system-videorooms)
- [Team (21 endpoints)](#tag-team)
- [Thread (6 endpoints)](#tag-thread)
- [User (21 endpoints)](#tag-user)
- [Voice (1 endpoints)](#tag-voice)
- [Work (53 endpoints)](#tag-work)
- [WorkTest (6 endpoints)](#tag-worktest)
- [Work_Event (15 endpoints)](#tag-work-event)
- [Work_User (1 endpoints)](#tag-work-user)
- [Data Schemas / Models](#data-schemas--models)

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/activity/{hash}`
**Summary**: Активность по hash  
**Operation ID**: `99115bf818597cf06c6f07d4ae29cc1f`  

#activity

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-arena"></a>
## Tag: Arena

### `GET` `/arena`
**Summary**: Список серверов с вашей подпиской  
**Operation ID**: `f5f55e73c0e9cf5c868ee8d41f5010fc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena`
**Summary**: Создать сервер  
**Operation ID**: `d869a2bf356b838b873911667cddfb12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, description, position, avatar)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/list`
**Summary**: Список все публичных серверов  
**Operation ID**: `f7e41624da916ea3e5ebfd9a80b64b4f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/validate/name`
**Summary**: Проверка имени  
**Operation ID**: `c08cc6369a035b745aade76c014829bc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}`
**Summary**: Информация о сервере  
**Operation ID**: `385a65d85fc7d9da2f4d0026921fd524`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/arena/{hash_server}`
**Summary**: Изменить настройки сервера  
**Operation ID**: `4c9317445f0c21fc3e7314f321f77abd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, description)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/avatar/{hash_avatar}`
**Summary**: Назначить аватарку  
**Operation ID**: `e963044ea3eb741e37852404b2133b1b`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_avatar` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/background`
**Summary**: Удалить фон  
**Operation ID**: `f80cafa7d894428820f00afca449676e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/background/{hash_background}`
**Summary**: Назначить фон  
**Operation ID**: `0d42052eceefa4045eab844d94f9399b`  

Перед загрузкой фона получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_background` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/confirm_join`
**Summary**: Подтверждать вход на сервер. только для приватного  
**Operation ID**: `14e536651d1c509074ec827eb533c1b0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/delete`
**Summary**: Удалить сервер  
**Operation ID**: `afab1f253793e594e962411f03e4763b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (code)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/delete`
**Summary**: Удалить сервер. запрос кода  
**Operation ID**: `72b972117928302a37d17f60b38730a0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/name`
**Summary**: Переименовать  
**Operation ID**: `70ec6e004a23bf5ca98a2d10c4a85439`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/owner`
**Summary**: Сменить владельца сервера. запрос кода  
**Operation ID**: `a2569453c77a90cc069fd600ad3e989e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/owner`
**Summary**: Сменить владельца сервера.  
**Operation ID**: `b0c75aab5e5d2c63c1ea432439b4830f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (code, user_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/position`
**Summary**: Установить позицию сервера в списке  
**Operation ID**: `0ca5f9c90c1af5155cc08544b929a9ce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/private`
**Summary**: Сделать сервер приватный  
**Operation ID**: `f63ff815d9c390379a8aba8c74eb88ab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/public`
**Summary**: Сделать сервер публичным  
**Operation ID**: `4ef4272d8234e021d6eeb0696a95346b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/settings/message_content_moderation`
**Summary**: Установить дефолт модерации лексики в каналах Arena-сервера  
**Operation ID**: `4ce08f237e0dba4dfe0327313f5cd20a`  

Дефолт модерации нежелательной лексики для каналов сервера (OFF/MASK/BLOCK). Каналы могут переопределять его через настройку канала (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов Arena-сервера (дополняет встроенный)  
**Operation ID**: `3c671aea24350cc0e35850854e0a699a`  

Дополнительные стоп-слова для Stage 1 в каналах сервера. Применяются вместе со встроенным словарём.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/settings/message_toxicity_moderation`
**Summary**: Установить дефолт ML-модерации токсичности в каналах Arena-сервера  
**Operation ID**: `1764708a0cbfc44230de4df112af13b7`  

Дефолт асинхронной ML-модерации токсичности для каналов сервера (OFF/DETECT). Каналы могут переопределять его (INHERIT наследует это значение).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-arena-banner"></a>
## Tag: Arena_Banner

### `GET` `/arena/banner/invite`
**Summary**: Был ли показан баннер приглашения пользователей  
**Operation ID**: `9ad3abea9079e61eead6dbcc029ba4c0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/banner/invite`
**Summary**: Поставить отметку был показан баннер приглашения  
**Operation ID**: `68e47c62e03becb38b87d44737a92cb9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `code` | `query` | `string` | Yes | Код приглашения из ссылки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/invite`
**Summary**: Список инвайтов на сервере  
**Operation ID**: `1ad5d0e8b352939f88e722a4c9f1bb32`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `email` | `query` | `boolean` | No | Показать только email приглашения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/invite`
**Summary**: Создать новую ссылку приглашения на сервер  
**Operation ID**: `39b0b80841987171e734638a198267bb`  

Если передаете email, то параметр limit_reg станет 1

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (limit_reg, expired_at, email, custom_roles)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/invite/{hash_invite}`
**Summary**: Удалить приглашение  
**Operation ID**: `1aa957b4fdc62c2fb216786140dc66bf`  

При удалении is_default будет создана новая ссылка

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_invite` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/arena/{hash_server}/invite/{hash_invite}`
**Summary**: Редактирование приглашения  
**Operation ID**: `bc52bb59596586b20b265d7b7828cca5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_invite` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (limit_reg, expired_at, custom_roles)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-arena-role"></a>
## Tag: Arena_Role

### `GET` `/arena/{hash_server}/role`
**Operation ID**: `8b40be9daef481ca8f8e18a0dd8bee01`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/role`
**Summary**: Добавить роль  
**Operation ID**: `e9125b958f8a95a27d2cfafdcf444dd5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, color, mention, description, private, show_separate, allow_mention, position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/role/chat/{hash_chat}`
**Summary**: Список ролей чата  
**Operation ID**: `8f0608b93677fe6fe6393a2927493ccb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/role/{hash_role}`
**Summary**: Удалить роль  
**Operation ID**: `41f0404dcbd4e2fd7a895620a970c674`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/arena/{hash_server}/role/{hash_role}`
**Summary**: Редактирование роли  
**Operation ID**: `686053a7b8fe37431abc9600b409e4c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, color, mention, description, private, show_separate, allow_mention, position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/role/{hash_role}`
**Summary**: Редактировать роль  
**Operation ID**: `c4e9e3b979d9d706fcb427b97434811d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `name` | `query` | `string` | No | Наименование |
| `color` | `query` | `string` | No |  |
| `mention` | `query` | `string` | No |  |
| `description` | `query` | `string` | No |  |
| `private` | `query` | `boolean` | No |  |
| `show_separate` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/role/{hash_role}/chat`
**Summary**: Список чатов  
**Operation ID**: `d74206fd486f717a69db99b7908b0c82`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/role/{hash_role}/chat/{hash_chat}`
**Summary**: Удалить чат  
**Operation ID**: `b6578ae3c382292b1596653905e1019a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/role/{hash_role}/chat/{hash_chat}`
**Summary**: Добавить чат  
**Operation ID**: `b148c32529a24c39cfdb1dac698d6533`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_chat` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/role/{hash_role}/setting`
**Summary**: Редактировать настройки роли  
**Operation ID**: `1f334d6186cdc387eb33ad02fd5bd377`  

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
| `view_users` | `query` | `boolean` | No |  |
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
| `message_manage` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/role/{hash_role}/user/{hash_user}/entry`
**Summary**: Добавить роль пользователя  
**Operation ID**: `f7c67f40962369919a5a735aeaeacedc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/role/{hash_role}/user/{hash_user}/exit`
**Summary**: Удалить роль пользователя  
**Operation ID**: `7184981d696e7400f83822e4f571887f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_role` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-arena-section"></a>
## Tag: Arena_Section

### `GET` `/arena/{hash_server}/section`
**Operation ID**: `f4b4cee25b3a21269a1e0f28b3d1e467`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/section`
**Operation ID**: `73ad24e711f3b534d18606ffd1455f21`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No | Наименование секции |
| `position` | `query` | `number` | No | Сортировка относительно других секций |
| `chat_type` | `query` | Array of `string` | No | Типы чатов |
| `icon` | `query` | `string` | No | Иконка |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/section/{hash_section}`
**Operation ID**: `527f2bf78f4daeb8a99f6cd5ef8c5926`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_section` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/section/{hash_section}`
**Operation ID**: `d68feba6b0f1160d5d9ef928f0a65b63`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_section` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No | Наименование секции |
| `position` | `query` | `number` | No | Сортировка относительно других секций |
| `chat_type` | `query` | Array of `string` | No | Типы чатов |
| `icon` | `query` | `string` | No | Иконка |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-arena-user"></a>
## Tag: Arena_User

### `GET` `/arena/{hash_server}/user`
**Summary**: Список пользователей сервера  
**Operation ID**: `b8e3f55747e61c1522a9ae0a6eb097e5`  

Сортировка по дате входа на сервер

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `status` | `query` | Object | No |  |
| `role` | `query` | Array of `string` | No | Hash ролей для фильтра |
| `order` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/user/entry`
**Summary**: Войти на сервер  
**Operation ID**: `50c87a684c7c456c51c57e035726d092`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `code` | `query` | `string` | No | Код приглашения из ссылки |
| `guest` | `query` | `boolean` | No | Войти как гость |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/user/exit`
**Summary**: Выйти с сервера  
**Operation ID**: `b4e46d1b5f7a7519b65fb8faffc13268`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/arena/{hash_server}/user/{hash_user}`
**Summary**: Информация о пользователи сервера  
**Operation ID**: `4f2c4e4d7420dec83eba6510d798ab14`  

Move to /user/{hash}

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/user/{hash_user}/accept`
**Summary**: Принять заявку на вход  
**Operation ID**: `6b1b1dcfe69e42c4cd70f2489bcc5b39`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/user/{hash_user}/banned`
**Summary**: Разблокировать пользователя  
**Operation ID**: `c341c0db55693cade3820811185c24c0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/arena/{hash_server}/user/{hash_user}/banned`
**Summary**: Заблокировать пользователя  
**Operation ID**: `443112ee0eccc9f7bd88c556b05a2270`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/arena/{hash_server}/user/{hash_user}/kick`
**Summary**: Выкинуть пользователя  
**Operation ID**: `c2a26ec36b56030b2a604b6e0065f1f8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/user/{hash_user}/nickname`
**Summary**: Назначить новый ник пользователю на сервере  
**Operation ID**: `73030196848b2dddaced4a6e01fbf70e`  

Меняет ник на конкретном сервере

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `nickname` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/arena/{hash_server}/user/{hash_user}/reject`
**Summary**: Отклонить заявку на вход  
**Operation ID**: `d47f1a967dede8ffa0433387f756e008`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_server` | `path` | `string` | Yes |  |
| `hash_user` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-auth"></a>
## Tag: Auth

### `GET` `/auth.list`
**Summary**: List of active sessions  
**Operation ID**: `58cb8bfb1dd6495025e8efc3c301d1d8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/auth.revoke`
**Summary**: Revoke authorization  
**Operation ID**: `11c974d8ac5adb3430d57ab0f3b22487`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/auth.revokeAll`
**Summary**: Revoke all authorization  
**Operation ID**: `59b622c84588ec6d27371d98c85448a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/biz.delUser`
**Summary**: Удаление пользователей  
**Operation ID**: `12ce9e4376ee0f54b1a0726392091a38`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | Array of `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/biz.getUsers`
**Operation ID**: `a231f285890d051c2d0c1a4aa61a509d`  

Список пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `search` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `order` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/biz/invite/domain`
**Summary**: Список доменов которые могут делать автоинвайт при авторизации  
**Operation ID**: `42c4a2a7d308481a9abee02a2af0cbd8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/biz/invite/domain`
**Summary**: Добавить домен в список  
**Operation ID**: `ea4df2c8459b2a8d879f48c107c81afa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `domain` | `query` | `string` | No | example domain.com |
| `domains` | `query` | Array of `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/biz/invite/domain/{hash}`
**Summary**: Удалить домен из списка  
**Operation ID**: `10420a27c2b47b158f88490504c45ee4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/biz/notify/new_user`
**Summary**: Кому отправлять оповещения о новом сотруднике  
**Operation ID**: `c3e827067ca01468cd416adc37656c59`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-Company-Notify-New-User` | Yes | Кому приходит оповещение о новом сотруднике |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-bookmark"></a>
## Tag: Bookmark

### `GET` `/bookmark`
**Summary**: Парсим ссылку на иконку/наименование  
**Operation ID**: `80f9b5f11218cbf6119e520494b7e7ee`  

!Временный метод. В будущем это должен делать фронт

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `url` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/bookmark`
**Summary**: Добавление закладки  
**Operation ID**: `80b573bbb372e273e23775983a68f816`  

Создает объект закладка в чате

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Создать закладку с привязкой к чату |
| `title` | `query` | `string` | Yes | Наименование закладки |
| `url` | `query` | `string` | No | Ссылка |
| `sort` | `query` | `number` | No |  |
| `icon` | `query` | `string` | No | Иконка в base64 |
| `attachment_id` | `query` | `string` | No | UUID файлы |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/bookmark/chat/{hash}`
**Summary**: Список по чату  
**Operation ID**: `2e403ba7fa15e8e12f7cb4cd3231d9c5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/bookmark/{hash}`
**Summary**: Удаление закладки  
**Operation ID**: `ba78ab57606a838c24c1031feeeaec73`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/bookmark/{hash}/folder`
**Summary**: Назначение папки для закладки  
**Operation ID**: `74c7fc606c6234f7f305c4e57ea71ff7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `folder_id` | `query` | `string` | No | Если параметр пустой, то произойдет отвязка от папки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/bookmark/{hash}/icon`
**Summary**: Назначение нового icon  
**Operation ID**: `15fd1f5b8d06e61e3e572a485ef6d058`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (icon)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/bookmark/{hash}/sort`
**Summary**: Сортировка  
**Operation ID**: `b5fdf9779de36c47eb49d990912b599c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sort` | `query` | `number` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/bookmark/{hash}/title`
**Summary**: Назначение нового заголовка закладки  
**Operation ID**: `83970de793aecdf328d67c557990daae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/bookmark/{hash}/url`
**Summary**: Назначение нового url  
**Operation ID**: `a4eb326fe94022910fe9a774d5c82cb1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `url` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-chat"></a>
## Tag: Chat

### `POST` `/chat`
**Summary**: Создание чата/канала/треда  
**Operation ID**: `d0afe26060bc1e6077cc2bb944bf4858`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, type, section_id, work_id, message_hash, watcher, is_voice, arena_id, is_company, company_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat.disableTab`
**Summary**: Выключить вкладку  
**Operation ID**: `ada6be58a6d5bd3ab3152c0345013751`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (hash, name)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/activity`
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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/allow_invite`
**Summary**: Список чатов куда можно пригласить(или нет)  
**Operation ID**: `ab064ad26fcac820427a3d419edebf14`  

В ответ придет hash чата и поле add. Поле add=true если пользователь админ/овнер чата или у чата стоит настройка user_add_user=true

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/channel/list`
**Summary**: Список публичных каналов  
**Operation ID**: `31fe38a1b6f31e15ee0f5b798574f36a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 500 |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `company_id` | `query` | `integer` | No |  |
| `type` | `query` | `string` | No | По умолчанию ACTIVE |
| `only_my` | `query` | `boolean` | No | Участник чатов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/channel/list/count`
**Summary**: Кол-во доступных каналов  
**Operation ID**: `c22b14dffa9dce81c0cbe643989d6c9c`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/conversation`
**Summary**: Получение чата с типом беседа  
**Operation ID**: `5f989f268650ce7edd0a8e73dd3c892b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `users` | `query` | Array of `string` | Yes | Список пользователей (uuid) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/conversation`
**Summary**: Создание чата с типом беседа  
**Operation ID**: `32118447cce50e5f14abcdf7d2d6f1be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `users` | `query` | Array of `string` | Yes | Список пользователей (uuid) |
| `section_id` | `query` | `string` | No | Идентификатор раздела |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/count/unread`
**Summary**: Каунтеры новых сообщений по чатам  
**Operation ID**: `66542fcb1b6589c43662772ece9babf9`  

Без указания hash возвращает данные по всем чатам где состоит пользователь

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Идентификаторы чатов |
| `full` | `query` | `boolean` | No | Вернуть счётчики + метки (last_read_at_ms, last_received_at_ms, last_message_at, hidden_at) по всем видимым чатам, а не только по непрочитанным |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/draft`
**Summary**: Список всех черновиков по всем чатам где пользователь участник  
**Operation ID**: `2e71cd6ce30e9510ac15523967513f6f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды (вернет все записи которые обновились от данной метки) |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `light` | `query` | `boolean` | No | Лёгкий формат: для лички не отдаётся settings, а draft берётся из /drafts (opt-in фронтом) |
| `no_counters` | `query` | `boolean` | No | Не считать count_unread/count_unread_alpha/reactions в списке (вернутся 0/null). Бейджи брать из /chat/counters. Резко ускоряет первичную загрузку (opt-in фронтом). |
| `paginate` | `query` | `boolean` | No | Пагинация основного списка (только первичная загрузка без date). Использует limit/offset, сортировка по last_message_at DESC. В ответе response.more=true, если есть ещё страницы — грузить фоном, увеличивая offset. Если параметр не передан — поведение задаётся env CHAT_GET_DEFAULT_PAGINATE (по умолчанию выкл = весь список, совместимость). paginate=0 принудительно отключает. |
| `message_direct_only` | `query` | `boolean` | No | Превью последнего сообщения (message) считать только для личных чатов (личка/беседа/локальный); каналам придёт null. Для режима "Секции", где превью каналов не нужно: убирает самый тяжёлый подзапрос по каналам, при этом лички приходят с превью одним запросом (без дедупа с /chat/get/direct). |
| `no_draft` | `query` | `boolean` | No | Не считать признак черновика (draft вернётся null). Убирает отдельный запрос с двумя EXISTS (message_file/link). Черновики брать из /drafts. |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/get/topic`
**Summary**: Список топиков / Синхронизация списка топиков  
**Operation ID**: `49af8b80e8451802b3613c74c613b6ba`  

#get #thread #topic  Только треды по сообщениям где пользователь участник(вотчер)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/hidden`
**Summary**: Скрыть чаты  
**Operation ID**: `2b459a1639c6a3deb36187334cd1ff07`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (hashes)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/info`
**Summary**: Статичная инфа о чате (CHAT_INFO)  
**Operation ID**: `811295365f2de503faec2558ba8f8bb6`  

Статичная информация о чате + settings (кэшируемая). Не содержит счётчиков/реакций/меток — их брать из /chat/counters и списка.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: `Ref: Chat-View-Info-ChatStatic`  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/last_messages`
**Summary**: Последние сообщения по чатам (батч)  
**Operation ID**: `82cbcd1e512ca5eba8d21b8a59f98d40`  

Последнее сообщение каждого чата пользователя одним батчем. Позволяет держать список чатов в кэше без превью, а превью догружать отдельно (как счётчики). Ответ — объект { "<hash>": Message|null }. С date=<метка> вернёт только чаты, где последнее сообщение изменилось (дельта).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Ограничить конкретными чатами (иначе — по всем видимым) |
| `date` | `query` | `integer` | No | Дельта: только чаты, где last_message_at >= метки (UTC, сек) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `500` |  |  |

### `GET` `/chat/link/check`
**Summary**: Проверка доступности индивидуальной ссылки  
**Operation ID**: `ffe31e7bf604fd2ef50b971520d6437f`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/list/count`
**Operation ID**: `0cfbe76ba252d46ccd45b3483951fe3f`  

Колличиство чатов где ты участник

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `is_archive` | `query` | `boolean` | No | Вернуть только архивные чаты |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/list/static`
**Summary**: Список чатов (статика)  
**Operation ID**: `3cecfa24344bc28af980199fb7b04d22`  

Список чатов, только СТАТИКА: без счётчиков/реакций/меток и без последнего сообщения (самые тяжёлые подзапросы не считаются). Счётчики+метки брать из /chat/counters?full=1, последнее сообщение — из /chat/last_messages. ВСЕГДА возвращает полный список (без пагинации) — для корректной раскладки по папкам/секциям/сортировке. Поддерживает фильтры (arena_id/is_private/is_archive) и дельту (date). Эквивалент /chat/get?light=1&no_counters=1&no_message=1.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Идентификатор арены |
| `is_private` | `query` | `boolean` | No | Только личка/беседы |
| `is_archive` | `query` | `boolean` | No | Только архивные |
| `date` | `query` | `integer` | No | Дельта: вернуть только изменившиеся с указанной метки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success |  |
| `400` |  |  |
| `401` |  |  |
| `500` |  |  |

### `GET` `/chat/popular`
**Summary**: Популярные чаты  
**Operation ID**: `ec45c800f46de9c1ad2023958807a0b2`  

#popular

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/request`
**Summary**: Запрос на вход / вход  
**Operation ID**: `d73d2d4143b7a1a4476f425031c42faf`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Хэш |
| `link` | `query` | `string` | No | Остальная ссылка |
| `short_link` | `query` | `string` | No | Индивидуальная ссылка |
| `answer` | `query` | `string` | No | Ответ на вопрос |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/request/{hash}`
**Summary**: Отклонить вход пользователя  
**Operation ID**: `beefa74572a25c09a3325960374daa37`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/request/{hash}`
**Summary**: Подтвердить вход пользователя  
**Operation ID**: `4882319790f1d2b7b58d6a035fef4bee`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/unhidden`
**Summary**: Отобразить чаты  
**Operation ID**: `c4f05aa666a8f9bc789adbb9121b649d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (hashes)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}`
**Summary**: Subject information  
**Operation ID**: `8d0be51f3ac4829cd80199dc79ac616a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/chat/{hash}`
**Summary**: Редактирование чата  
**Operation ID**: `de52ba0cc014c03957d0a1d47377551b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, hidden_after)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}`
**Summary**: Редактирование чата/канала  
**Operation ID**: `154817485556201e69739523989487e9`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | Yes |  |
| `description` | `query` | `string` | No | Описание |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/active_tab`
**Summary**: Список активных табов и приложений  
**Operation ID**: `a373b902d7e16bb7fa1bf1e90938100c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/activity`
**Summary**: Start typing/record  
**Operation ID**: `4ea75cd82fc962cfff5bbf207d2c68d7`  

В ответ придет событие activity-start при завершении activity-end

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_record` | `query` | `boolean` | No | Запись аудио |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/add_user_all/disable`
**Summary**: Возможность любому добавлять пользователей в чат  
**Operation ID**: `5f6e7c7955cca13a911ba0952a1d60a6`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/add_user_all/enable`
**Summary**: Возможность любому добавлять пользователей в чат  
**Operation ID**: `9cb68bcab95cd0329aef19eafd19771a`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/administrator/change`
**Summary**: Назначить/снять права администратора  
**Operation ID**: `ad84382b82b3bc910e03830df3b01143`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `users` | `query` | Array of `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/archive`
**Summary**: Достать из архива  
**Operation ID**: `264ee4a0a812b6029581440142c5c8e6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/archive`
**Summary**: Отправить в архив  
**Operation ID**: `2c0b077881791691e5ec18097e007a78`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/attachments`
**Summary**: Список файлов чата  
**Operation ID**: `259763d260ef7812bac1b123fd02f1f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `sort` | `query` | `Ref: Types-File-Sort` | No |  |
| `type` | `query` | Array of `Ref: Types-File-Type` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/avatar`
**Summary**: Удалить аватарку у чата  
**Operation ID**: `1d369b2b65bbb95e1731c15c4f99f155`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/avatar/{avatar_hash}`
**Summary**: Добавить аватарку в чат  
**Operation ID**: `c317a5ea007496d00b8f530c03d5297a`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `avatar_hash` | `path` | `string` | Yes | Идентификатор аватарки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/change/channel_or_group`
**Summary**: Поменять канал в группу и наоборот  
**Operation ID**: `bae9d32535cbf313aecf7e19562b54e8`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/change/conversation_to_group`
**Summary**: Конвертировать беседу в группу  
**Operation ID**: `f1b08063b881cce297da5811cb7d0520`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/change/notification`
**Summary**: Изменение настроек оповещения в чате|треде  
**Operation ID**: `99ba45edbecd11e593bc3f21e12778b2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `type` | `query` | `Ref: Types-Chat-Notification-Type` | Yes | Тип оповещения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/change/sound`
**Summary**: Назначаем звук оповещение для чата  
**Operation ID**: `427ed09aac47ae9e50803e6bab7250b3`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sound` | `query` | `Ref: Types-Chat-Notification-Sound` | Yes | Наименование звука |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/count/pin/message`
**Operation ID**: `25ac92d38cf2fbe820d73133bfeb3d51`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/delete`
**Summary**: Удалить канал/группу  
**Operation ID**: `c2718c78c0d29063384366bf79ca8a10`  

Событие chat-deleted в канал chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/description`
**Operation ID**: `beefee76cc35c059c4344fdebb209c69`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `description` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/draft`
**Operation ID**: `d659885e980a417453a97c045ce6f5d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/draft`
**Summary**: Get draft message in subject  
**Operation ID**: `0afdbc979e67c5e4c911a71e7fd8b9ff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/draft`
**Summary**: Set draft message and file in subject  
**Operation ID**: `b67764f033c489d1b1507c696dbc3c6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `query` | `string` | No |  |
| `files` | `query` | Array of `integer` | No |  |
| `links` | `query` | Array of `string` | No |  |
| `requestID` | `query` | `string` | No | Переменная просто для пробрасывания в сокет |
| `attachments` | `query` | Array of `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/event/end`
**Summary**: Finished event user  
**Operation ID**: `ca441c016fdb857ce179ba8a184c7790`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/event/start`
**Summary**: Start event user  
**Operation ID**: `74cebe04905588ab711e343a3744486c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `event` | `query` | `Ref: Types-Chat-User-Event` | Yes | Тип события |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/export`
**Summary**: Выгрузить чат в файл  
**Operation ID**: `4429f28cd6da7168d37d697479f79d40`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `from_date` | `query` | `integer` | No |  |
| `to_date` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/go_date`
**Operation ID**: `1b77732204f380c6bce1db94f8729e29`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `date` | `query` | `integer` | Yes | Timestamp UTC-0 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/hidden`
**Summary**: Скрыть чат  
**Operation ID**: `3c7469e92ed948d1f5c3e2bc86719995`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/history`
**Summary**: Очистить историю по чату  
**Operation ID**: `71c7f6fb65c31565c5ee575d129b649f`  

#chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/history/disable`
**Summary**: Выключить отображении истории, сообщения будут доступны от даты входа в чат  
**Operation ID**: `550dd722629c633bea2a0a63f8e22764`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/history/enable`
**Summary**: Включить отображение истории, будут доступны все сообщения от даты создания  
**Operation ID**: `00fe278856a5e2bb1cdf321bddc66eff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/link`
**Summary**: Удалить индивидуальную ссылку на чат  
**Operation ID**: `c9924b05f64a8b4d0bc2e4e1acfd9b4c`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/link`
**Summary**: Назначить индивидуальную ссылку чату  
**Operation ID**: `e3a28d0c5573e675f518d325b4a72aee`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `link` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/link_other`
**Summary**: Удалить остальную ссылку  
**Operation ID**: `194d1b827c4f06b6bf037bfe346972fb`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `link` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/link_other`
**Summary**: Получить список всех остальных ссылок  
**Operation ID**: `903f0cf1687faa7505b1b86ab89a36d7`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/link_other`
**Summary**: Сгенерировать новую остальную ссылку  
**Operation ID**: `45d4208584f5c835b386f0f6904bfa20`  

#link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/links`
**Summary**: List of chat links  
**Operation ID**: `46537c4fcbbff320675bcae115ce5c04`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `sort` | `query` | `Ref: Types-Link-Sort` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/notification`
**Summary**: Enable / Disable Popup Alerts  
**Operation ID**: `15087723d368ada4e68779d66847b7c5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `enabled` | `query` | `boolean` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/out`
**Summary**: Выход из чата  
**Operation ID**: `d42476472d2679389317e13932ebd7a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/owner`
**Summary**: Назначить владельца канала  
**Operation ID**: `244975473a5f19f806904c695a083b08`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/position`
**Summary**: Изменить позицию чата. для общих секций  
**Operation ID**: `2a76e1d2dda8329db34c2b025d54d95b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `value` | `query` | `number` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/reaction/allowed`
**Summary**: Установить список разрешенных реакций  
**Operation ID**: `a5e9103570c5fa376df96d1bff9d47dd`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `values` | `query` | Array of `string` | No | Список реакций |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/reaction/forbidden`
**Summary**: Установить список запрещенных реакций  
**Operation ID**: `321968754894ee3a926823c76a358255`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `values` | `query` | Array of `string` | No | Список реакций |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/request`
**Summary**: Список запросов на вход  
**Operation ID**: `12ff3ecb29981fd53b45ea17c4cf7ac0`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/section/{section_hash}`
**Summary**: Назначить секцию чату (Публичную)  
**Operation ID**: `13b691a2227d9a8529f87aae350b6f2d`  

Назначает только секцию компании или арены

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `section_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/change_sender`
**Summary**: Установить настройку change_sender (настройка только для админа/овнера чата)  
**Operation ID**: `870dec623fb6af0a2d9f1a478142fb7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в канале)  
**Operation ID**: `9d0bcd772e2e084af3ef884c7439a95a`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в канале)  
**Operation ID**: `fa2bf1633b4cb5c28bd930037d055406`  

Переопределение настройки асинхронной ML-модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/slow_mode`
**Summary**: Медленный режим канала (настройка только для админа/овнера чата)  
**Operation ID**: `45585c47e3b19926ca426442e2ce14bf`  

Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `4d3b5cb41f13006fc53f91697e58139b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `eba6c0e06fdad82e361b631b0ebd2aea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `eca151302b60ce6d7f7e70a896282838`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/sound`
**Summary**: Список звуков  
**Operation ID**: `c681a9f4c7be7f96e85121b197c467ce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/sound`
**Operation ID**: `cf53c26f7345575b854c1b2b51581f56`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sound_id` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/sound`
**Summary**: Sound On / Off  
**Operation ID**: `0058b76cd3a6b3cdf411b4c8ba5945ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `enabled` | `query` | `boolean` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/status`
**Summary**: Назначить статус чата  
**Operation ID**: `00b3cc2d713e9c294ef38d346c5e7428`  

Только голосовые

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `status` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/status/read`
**Summary**: Set subject status is_unread=false and read all message and all thread  
**Operation ID**: `15dd63f4f405b1a1acc4496c0a9bc576`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/status/unread`
**Summary**: Set subject status is_unread=true  
**Operation ID**: `c50c6fcac18a166fb29b5994ac7b3114`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/title`
**Summary**: Сменить наименование  
**Operation ID**: `59a7369beddaeed5563f42a0e05d74de`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/unhidden`
**Summary**: Отобрзить чат  
**Operation ID**: `892cf26673c4563f5279b6d925083717`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/user`
**Summary**: Удалить пользователя из чата  
**Operation ID**: `475508a521e0f04fba542bddd03945b7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/user`
**Summary**: Добавление участника(ов) в чат  
**Operation ID**: `747f083bc2011755c320b16f43c09ca4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `users` | `query` | Array of `string` | No | Список Хэшей пользователей |
| `all_users_company` | `query` | `boolean` | No | Добавить всех сотрудников компании (Будет проигнорирован параметр users) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/watcher`
**Summary**: Удаление наблюдателя|ей  
**Operation ID**: `97cd5b25f7b311024f31c7fdfc5b9f7b`  

Удаляет пользователя или пользователей из списка наблюдателей если они там есть

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/watcher`
**Summary**: Список наблюдателей  
**Operation ID**: `d62415e6d1d55e1c60a09ac0ff62737d`  

Список наблюдателей тредса

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/watcher`
**Summary**: Добавление наблюдателя|ей  
**Operation ID**: `d325abe77d7958e3808f7f1927a7827b`  

Добавляет пользователя или пользователей в список наблюдателей если их там нету

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/write/end`
**Summary**: Finished typing/recording audio  
**Operation ID**: `a9256f6a5a3cd0056b8172be4175dad3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_audio` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/write/start`
**Summary**: Start typing/record audio  
**Operation ID**: `f230d12fa9e6fa57e0aacbe50a791321`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `is_audio` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/write_message/disable`
**Summary**: Возможность оставлять сообщения выключение  
**Operation ID**: `35d017970a4770ff9485ef95e888659e`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/write_message/enable`
**Summary**: Возможность оставлять сообщения включение  
**Operation ID**: `61f3d3a9176f532a599b67a87aa92b01`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/draft`
**Operation ID**: `d659885e980a417453a97c045ce6f5d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/draft`
**Summary**: Get draft message in subject  
**Operation ID**: `0afdbc979e67c5e4c911a71e7fd8b9ff`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/draft`
**Summary**: Set draft message and file in subject  
**Operation ID**: `b67764f033c489d1b1507c696dbc3c6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `message` | `query` | `string` | No |  |
| `files` | `query` | Array of `integer` | No |  |
| `links` | `query` | Array of `string` | No |  |
| `requestID` | `query` | `string` | No | Переменная просто для пробрасывания в сокет |
| `attachments` | `query` | Array of `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-chat-get"></a>
## Tag: Chat_Get

### `GET` `/chat/activity`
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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/allow_invite`
**Summary**: Список чатов куда можно пригласить(или нет)  
**Operation ID**: `ab064ad26fcac820427a3d419edebf14`  

В ответ придет hash чата и поле add. Поле add=true если пользователь админ/овнер чата или у чата стоит настройка user_add_user=true

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/channel/list`
**Summary**: Список публичных каналов  
**Operation ID**: `31fe38a1b6f31e15ee0f5b798574f36a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 500 |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `company_id` | `query` | `integer` | No |  |
| `type` | `query` | `string` | No | По умолчанию ACTIVE |
| `only_my` | `query` | `boolean` | No | Участник чатов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/channel/list/count`
**Summary**: Кол-во доступных каналов  
**Operation ID**: `c22b14dffa9dce81c0cbe643989d6c9c`  

#channel

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `light` | `query` | `boolean` | No | Лёгкий формат: для лички не отдаётся settings, а draft берётся из /drafts (opt-in фронтом) |
| `no_counters` | `query` | `boolean` | No | Не считать count_unread/count_unread_alpha/reactions в списке (вернутся 0/null). Бейджи брать из /chat/counters. Резко ускоряет первичную загрузку (opt-in фронтом). |
| `paginate` | `query` | `boolean` | No | Пагинация основного списка (только первичная загрузка без date). Использует limit/offset, сортировка по last_message_at DESC. В ответе response.more=true, если есть ещё страницы — грузить фоном, увеличивая offset. Если параметр не передан — поведение задаётся env CHAT_GET_DEFAULT_PAGINATE (по умолчанию выкл = весь список, совместимость). paginate=0 принудительно отключает. |
| `message_direct_only` | `query` | `boolean` | No | Превью последнего сообщения (message) считать только для личных чатов (личка/беседа/локальный); каналам придёт null. Для режима "Секции", где превью каналов не нужно: убирает самый тяжёлый подзапрос по каналам, при этом лички приходят с превью одним запросом (без дедупа с /chat/get/direct). |
| `no_draft` | `query` | `boolean` | No | Не считать признак черновика (draft вернётся null). Убирает отдельный запрос с двумя EXISTS (message_file/link). Черновики брать из /drafts. |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/get/topic`
**Summary**: Список топиков / Синхронизация списка топиков  
**Operation ID**: `49af8b80e8451802b3613c74c613b6ba`  

#get #thread #topic  Только треды по сообщениям где пользователь участник(вотчер)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/info`
**Summary**: Статичная инфа о чате (CHAT_INFO)  
**Operation ID**: `811295365f2de503faec2558ba8f8bb6`  

Статичная информация о чате + settings (кэшируемая). Не содержит счётчиков/реакций/меток — их брать из /chat/counters и списка.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: `Ref: Chat-View-Info-ChatStatic`  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/last_messages`
**Summary**: Последние сообщения по чатам (батч)  
**Operation ID**: `82cbcd1e512ca5eba8d21b8a59f98d40`  

Последнее сообщение каждого чата пользователя одним батчем. Позволяет держать список чатов в кэше без превью, а превью догружать отдельно (как счётчики). Ответ — объект { "<hash>": Message|null }. С date=<метка> вернёт только чаты, где последнее сообщение изменилось (дельта).

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Ограничить конкретными чатами (иначе — по всем видимым) |
| `date` | `query` | `integer` | No | Дельта: только чаты, где last_message_at >= метки (UTC, сек) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `500` |  |  |

### `GET` `/chat/list/static`
**Summary**: Список чатов (статика)  
**Operation ID**: `3cecfa24344bc28af980199fb7b04d22`  

Список чатов, только СТАТИКА: без счётчиков/реакций/меток и без последнего сообщения (самые тяжёлые подзапросы не считаются). Счётчики+метки брать из /chat/counters?full=1, последнее сообщение — из /chat/last_messages. ВСЕГДА возвращает полный список (без пагинации) — для корректной раскладки по папкам/секциям/сортировке. Поддерживает фильтры (arena_id/is_private/is_archive) и дельту (date). Эквивалент /chat/get?light=1&no_counters=1&no_message=1.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No | Идентификатор арены |
| `is_private` | `query` | `boolean` | No | Только личка/беседы |
| `is_archive` | `query` | `boolean` | No | Только архивные |
| `date` | `query` | `integer` | No | Дельта: вернуть только изменившиеся с указанной метки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success |  |
| `400` |  |  |
| `401` |  |  |
| `500` |  |  |

### `GET` `/chat/popular`
**Summary**: Популярные чаты  
**Operation ID**: `ec45c800f46de9c1ad2023958807a0b2`  

#popular

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}`
**Summary**: Subject information  
**Operation ID**: `8d0be51f3ac4829cd80199dc79ac616a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/export`
**Summary**: Выгрузить чат в файл  
**Operation ID**: `4429f28cd6da7168d37d697479f79d40`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `from_date` | `query` | `integer` | No |  |
| `to_date` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/change_sender`
**Summary**: Установить настройку change_sender (настройка только для админа/овнера чата)  
**Operation ID**: `870dec623fb6af0a2d9f1a478142fb7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в канале)  
**Operation ID**: `9d0bcd772e2e084af3ef884c7439a95a`  

Переопределение настройки модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в канале)  
**Operation ID**: `fa2bf1633b4cb5c28bd930037d055406`  

Переопределение настройки асинхронной ML-модерации для конкретного канала. INHERIT — наследовать значение рабочей области

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/require_tag`
**Summary**: Требовать тег при создании сообщения(публикации)  
**Operation ID**: `73e31612dda3ce31c18d441e9b753dd7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/slow_mode`
**Summary**: Медленный режим канала (настройка только для админа/овнера чата)  
**Operation ID**: `45585c47e3b19926ca426442e2ce14bf`  

Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `4d3b5cb41f13006fc53f91697e58139b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `eba6c0e06fdad82e361b631b0ebd2aea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/chat/{hash}/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `eca151302b60ce6d7f7e70a896282838`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/tag`
**Summary**: Список тегов канала  
**Operation ID**: `eb79cdf570425ddf4e74f4e3dd0fc66d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/tag`
**Summary**: Создать тег  
**Operation ID**: `7b32f1bc86cfd8ce2ea690040ad73d36`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, color, admin_only, position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/tag/{hash_tag}`
**Summary**: Удалить тег  
**Operation ID**: `302121e44dfc19154a220846a4361ef0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/chat/{hash}/tag/{hash_tag}`
**Summary**: Редактировать тег  
**Operation ID**: `7ee09fb805d903a90c08292f219e9494`  

Если параметр не передавать он будет проигнорирован

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `hash_tag` | `path` | `string` | Yes | Идентификатор тега |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, color, admin_only, position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/user`
**Summary**: Добавление участника(ов) в чат  
**Operation ID**: `747f083bc2011755c320b16f43c09ca4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `users` | `query` | Array of `string` | No | Список Хэшей пользователей |
| `all_users_company` | `query` | `boolean` | No | Добавить всех сотрудников компании (Будет проигнорирован параметр users) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company`
**Summary**: Информация о компании  
**Operation ID**: `a46b7ff16083d960a0643cfa0b2cbd3a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No | Идентификатор компании |
| `date` | `query` | `integer` | No | Дата обновления. Вернет полный профиль если дата меньше дате по базе |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/company`
**Summary**: Изменить данные по компании  
**Operation ID**: `9cf577fbcc5434bf3e2d038d1e911c76`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, title, description)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company`
**Summary**: Создание компании  
**Operation ID**: `2984122ba195914652fcdc058b3a88e8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (domain, title, description)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/avatar/{hash}`
**Summary**: Добавить аватарку  
**Operation ID**: `ef9a8cc2ccb8df3f610a7f2f6bad8496`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/background`
**Summary**: Удалить фон  
**Operation ID**: `396df91dec9c3cca67bb6e4f1b95f644`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/background/{hash_background}`
**Summary**: Установить фон  
**Operation ID**: `ad71b9ef036a0159e76e5d051ac42766`  

Перед загрузкой фона получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_background` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/banner/invite`
**Summary**: Был ли показан баннер приглашения пользователей  
**Operation ID**: `5d8c722bae25c72d9aaafc86d2dd4ea5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/banner/invite`
**Summary**: Поставить отметку был показан баннер приглашения  
**Operation ID**: `d07ecdcc06c70be180fbdc518481e6ac`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/children`
**Summary**: Список нижестоящих компаний + моя компания  
**Operation ID**: `ec895e6ecdee36194746344efe2eec49`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/count/user`
**Summary**: Кол-во участников компании  
**Operation ID**: `03e6bb0448d2dc35bf8ba00038d10c9e`  

Список участников компании исключая удаленных

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/domain`
**Summary**: Проверка свободности домена (@domain)  
**Operation ID**: `2c8c65f65c48c693d58ab42960ab014b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Имя компании |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/domain`
**Summary**: Изменить домен компании  
**Operation ID**: `af7805db9dc6cd99c447fcade9f0c102`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/emoji_status`
**Summary**: Список базовых статусов пользователей  
**Operation ID**: `5289de9844db8a09a115764c53d6b446`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/emoji_status`
**Summary**: Сохранение базовых статусов пользователя  
**Operation ID**: `36c0085a67d70aed191ca485ea44acde`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/info/{name}`
**Summary**: Публичная информация о компании  
**Operation ID**: `e01dc97218e3545c7aa16099800dfa6b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `name` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/invite`
**Summary**: Список приглашений пользователей в компанию  
**Operation ID**: `1df9768ff2540f87ee3d22b672a8ff08`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/invite/link`
**Summary**: Создать пригласительную ссылку в компанию (на n+ человек)  
**Operation ID**: `9514572161741f3129c32d0055cf0533`  

Создает публичную ссылку с ограничением на кол-во регистраций<br>
В ответ придет ссылка при переходе на неё будет редирект на сайт с параметрами `?code=_hash_&domain=_company_name_`

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, count, expired_at)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/invite/user/{hash}`
**Summary**: Удалить/Отменить приглашение на конкретного пользователя  
**Operation ID**: `c6eec528603189c167ffb624a90c327f`  

Выставляет expired_at=now(), открепляет профиль от учетки и помечает профиль DELETE

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/invite/user/{hash}/resend`
**Summary**: Отправить повторно приглашение на email  
**Operation ID**: `b15af7d6bb010269aad904fd595c6c8f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/invite/{hash}`
**Summary**: Удалить приглашение  
**Operation ID**: `4c88590377af9e64866ce61b43f81226`  

Для ссылки выставляет expired_at=now()

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор приглашения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/organization`
**Summary**: Список всех компаний объединенных одним родителем  
**Operation ID**: `1b33267d96ccfd87b16e000c0f4f1966`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/position`
**Summary**: Изменить позицию компании  
**Operation ID**: `b662da55065086bc58dcc28ea610460e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/section`
**Operation ID**: `34124d3c38d68fe536c84dbb36abf93b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/section`
**Operation ID**: `e478bfcc977b2634d9169b9d31655621`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `title` | `query` | `string` | No | Наименование секции |
| `position` | `query` | `number` | No | Сортировка относительно других секций |
| `chat_type` | `query` | Array of `string` | No | Типы чатов |
| `icon` | `query` | `string` | No | Иконка |
| `chat_hash` | `query` | Array of `string` | No | ID чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/section/{hash}`
**Operation ID**: `4006e7a118033ebf0c37ff23d79ac5eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/section/{hash}`
**Operation ID**: `45fb4c62b2c5be77f07276051bcb0167`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No | Наименование секции |
| `position` | `query` | `number` | No | Сортировка относительно других секций |
| `chat_type` | `query` | Array of `string` | No | Типы чатов |
| `icon` | `query` | `string` | No | Иконка |
| `chat_hash` | `query` | Array of `string` | No | ID чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings`
**Summary**: Настрокий компании  
**Operation ID**: `09d89b91ce6421b87d78bcaf878056c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, who_can_create_channel, who_can_create_voice_channel, who_can_create_group, who_can_create_voice_group, who_can_invite_user, available_users_in_global_search, notification_new_user_in_company, view_contact_book_company, view_contact_book_organization, enable_integration, who_write_message_in_channel, who_can_archive_channel, who_can_add_users_in_group_or_channel, who_can_call_in_channel, who_can_call_in_group, who_can_create_team, message_content_moderation, message_toxicity_moderation, shared_cross_visibility)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/available_users_in_global_search`
**Summary**: Установить настройку available_users_in_global_search  
**Operation ID**: `eb1e600e23fb8ffef72b25c8890192d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/company_section`
**Summary**: Установить настройку company_section  
**Operation ID**: `5dd413da14c48dee65958efbc8e300bb`  

Создание системных секций происходит в момент включения

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/enable_integration`
**Summary**: Установить настройку enable_integration  
**Operation ID**: `8d76b026fad521214b625ff476d3839b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в каналах)  
**Operation ID**: `dca91a6d2f5a596cad9f1dafd58f4dc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_moderation_apply_to_dm`
**Summary**: Применять модерацию к личным сообщениям (DM)  
**Operation ID**: `fdcc6db343756db66cf2f9becb71b0e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов рабочей области (дополняет встроенный)  
**Operation ID**: `3898635bef0bbace1b02881fe03e2cce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в каналах)  
**Operation ID**: `109e6629857ed05cb38f8b51bc01e308`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/notification_new_user_in_company`
**Summary**: Установить настройку notification_new_user_in_company  
**Operation ID**: `166c47b2ac6c91d4da7e0a4deab167c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/view_contact_book_company`
**Summary**: Установить настройку view_contact_book_company  
**Operation ID**: `e92e266e3562d20e60078e42a36426eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `b3f35f20608125ee456d4822fb51e357`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `dd08e5e729f0892beb26b53278fefcf0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_create_channel`
**Summary**: Установить настройку who_can_create_channel  
**Operation ID**: `343a77bafbf6fb894b9afee48e8ff440`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_create_group`
**Summary**: Установить настройку who_can_create_group  
**Operation ID**: `aa11987c64610ce08f6251dcff6f4b78`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_invite_user`
**Summary**: Установить настройку who_can_invite_user  
**Operation ID**: `3489a40275192fa11d949fa716004dfe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `26dc1720177bbcd3d59a571f7fb9e5ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/user`
**Summary**: Список участников компании  
**Operation ID**: `2958d41a0a8c72cbd4278d7c264e55bc`  

Возвращает список пользователей компании со структурой публичного профиля.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `q` | `query` | `string` | No | Строка поиска |
| `company_id` | `query` | `integer` | No |  |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `status` | `query` | Array of `Ref: Types-User-Status` | Yes | Статус |
| `role` | `query` | Object | No | Роль |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/user`
**Summary**: Создание пользователя  
**Operation ID**: `7d859f342b33bacb0ce077cb01d0f960`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `nickname` | `query` | `string` | Yes |  |
| `email` | `query` | `string` | Yes |  |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |
| `subject_hash` | `query` | Array of `string` | No | Только GUEST\|\|MULTI_GUEST |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/user/count`
**Summary**: Возвращает кол-во участников  
**Operation ID**: `60db798bda8bba5ffb19da9c6169ab3f`  

Возвращает кол-во участников

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/user/guest/{hash}/chat`
**Summary**: Список чатов в которых состоит GUEST|MULTI_GUEST  
**Operation ID**: `bf619577c1ca8fcf99aecb7a54d4243a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/user/{hash}`
**Summary**: Удаление пользователя  
**Operation ID**: `c9ec65e674aacbefad83d5f4caa0ee37`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/user/{hash}`
**Summary**: Редактировать пользователя  
**Operation ID**: `4d070ca548b989211fdd510c6e149c8d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, email, nickname, job_position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/user/{hash}/owner`
**Summary**: Сменить владельца  
**Operation ID**: `1783bff9cbb2bc2e99b28316188b9450`  

Доступен для OWNER. Сначала вызовете метод без указания code. Получите его на почту и вызовете метод второй раз с указанием code

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, code)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/invite/link`
**Summary**: Создать пригласительную ссылку в компанию (на n+ человек)  
**Operation ID**: `9514572161741f3129c32d0055cf0533`  

Создает публичную ссылку с ограничением на кол-во регистраций<br>
В ответ придет ссылка при переходе на неё будет редирект на сайт с параметрами `?code=_hash_&domain=_company_name_`

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, count, expired_at)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/invite/user/{hash}`
**Summary**: Удалить/Отменить приглашение на конкретного пользователя  
**Operation ID**: `c6eec528603189c167ffb624a90c327f`  

Выставляет expired_at=now(), открепляет профиль от учетки и помечает профиль DELETE

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/invite/user/{hash}/resend`
**Summary**: Отправить повторно приглашение на email  
**Operation ID**: `b15af7d6bb010269aad904fd595c6c8f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/invite/{hash}`
**Summary**: Удалить приглашение  
**Operation ID**: `4c88590377af9e64866ce61b43f81226`  

Для ссылки выставляет expired_at=now()

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор приглашения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-company-settings"></a>
## Tag: Company_Settings

### `PUT` `/company/settings`
**Summary**: Настрокий компании  
**Operation ID**: `09d89b91ce6421b87d78bcaf878056c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, who_can_create_channel, who_can_create_voice_channel, who_can_create_group, who_can_create_voice_group, who_can_invite_user, available_users_in_global_search, notification_new_user_in_company, view_contact_book_company, view_contact_book_organization, enable_integration, who_write_message_in_channel, who_can_archive_channel, who_can_add_users_in_group_or_channel, who_can_call_in_channel, who_can_call_in_group, who_can_create_team, message_content_moderation, message_toxicity_moderation, shared_cross_visibility)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/available_users_in_global_search`
**Summary**: Установить настройку available_users_in_global_search  
**Operation ID**: `eb1e600e23fb8ffef72b25c8890192d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/company_section`
**Summary**: Установить настройку company_section  
**Operation ID**: `5dd413da14c48dee65958efbc8e300bb`  

Создание системных секций происходит в момент включения

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/enable_integration`
**Summary**: Установить настройку enable_integration  
**Operation ID**: `8d76b026fad521214b625ff476d3839b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_content_moderation`
**Summary**: Установить настройку message_content_moderation (модерация лексики в каналах)  
**Operation ID**: `dca91a6d2f5a596cad9f1dafd58f4dc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_moderation_apply_to_dm`
**Summary**: Применять модерацию к личным сообщениям (DM)  
**Operation ID**: `fdcc6db343756db66cf2f9becb71b0e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_moderation_custom_words`
**Summary**: Кастомный словарь стоп-слов рабочей области (дополняет встроенный)  
**Operation ID**: `3898635bef0bbace1b02881fe03e2cce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/message_toxicity_moderation`
**Summary**: Установить настройку message_toxicity_moderation (ML-модерация токсичности в каналах)  
**Operation ID**: `109e6629857ed05cb38f8b51bc01e308`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/notification_new_user_in_company`
**Summary**: Установить настройку notification_new_user_in_company  
**Operation ID**: `166c47b2ac6c91d4da7e0a4deab167c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/view_contact_book_company`
**Summary**: Установить настройку view_contact_book_company  
**Operation ID**: `e92e266e3562d20e60078e42a36426eb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_archive_channel`
**Summary**: Установить настройку who_can_archive_channel  
**Operation ID**: `b3f35f20608125ee456d4822fb51e357`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_archive_group`
**Summary**: Установить настройку who_can_archive_group  
**Operation ID**: `dd08e5e729f0892beb26b53278fefcf0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_create_channel`
**Summary**: Установить настройку who_can_create_channel  
**Operation ID**: `343a77bafbf6fb894b9afee48e8ff440`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_create_group`
**Summary**: Установить настройку who_can_create_group  
**Operation ID**: `aa11987c64610ce08f6251dcff6f4b78`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_can_invite_user`
**Summary**: Установить настройку who_can_invite_user  
**Operation ID**: `3489a40275192fa11d949fa716004dfe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/settings/who_write_message_in_channel`
**Summary**: Установить настройку who_write_message_in_channel  
**Operation ID**: `26dc1720177bbcd3d59a571f7fb9e5ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `q` | `query` | `string` | No | Строка поиска |
| `company_id` | `query` | `integer` | No |  |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `status` | `query` | Array of `Ref: Types-User-Status` | Yes | Статус |
| `role` | `query` | Object | No | Роль |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/company/user`
**Summary**: Создание пользователя  
**Operation ID**: `7d859f342b33bacb0ce077cb01d0f960`  

Доступен для ADMIN|OWNER.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `nickname` | `query` | `string` | Yes |  |
| `email` | `query` | `string` | Yes |  |
| `role` | `query` | `Ref: Types-User-Role` | Yes | Роль |
| `expire_at` | `query` | `integer` | No | Только GUEST\|\|MULTI_GUEST |
| `subject_hash` | `query` | Array of `string` | No | Только GUEST\|\|MULTI_GUEST |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/user/count`
**Summary**: Возвращает кол-во участников  
**Operation ID**: `60db798bda8bba5ffb19da9c6169ab3f`  

Возвращает кол-во участников

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `company_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/company/user/guest/{hash}/chat`
**Summary**: Список чатов в которых состоит GUEST|MULTI_GUEST  
**Operation ID**: `bf619577c1ca8fcf99aecb7a54d4243a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/company/user/{hash}`
**Summary**: Удаление пользователя  
**Operation ID**: `c9ec65e674aacbefad83d5f4caa0ee37`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `company_id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/user/{hash}`
**Summary**: Редактировать пользователя  
**Operation ID**: `4d070ca548b989211fdd510c6e149c8d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, email, nickname, job_position)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/company/user/{hash}/owner`
**Summary**: Сменить владельца  
**Operation ID**: `1783bff9cbb2bc2e99b28316188b9450`  

Доступен для OWNER. Сначала вызовете метод без указания code. Получите его на почту и вызовете метод второй раз с указанием code

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, code)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-file"></a>
## Tag: File

### `POST` `/file/generate_photo`
**Summary**: Генерация изображения на основе YandexART (возвращает base64)  
**Operation ID**: `fceef83f7d43828a26d0da59cdca5eaa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (text)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/file/server/upload`
**Summary**: Получение уникального URL для загрузки файла/аватарки  
**Operation ID**: `3003043f0d6c8736bf60ba175b88b507`  

Данный метод возвращает URL по которому вы можете произвести загрузку файла<br>
Для загрузки файла авторизация не нужна, ссылка одноразовая и позволяет загрузить только 1 файл<br>
Список ошибок данного метода:<br>
FILE_0001 - Incorrect server<br>
FILE_0002 - empty data<br>
FILE_0003 - not response server<br>
FILE_0004 - incorrect data server<br>
FILE_0005 - not response server<br>
FILE_0006 - incorrect data server<br>
<br><br>
Список ошибок файлового сервера:<br>
FILE_0000 - ERROR SERVER<br>
FILE_0001 - no auth<br>
FILE_0002 - incorrect key<br>
FILE_0003 - no upload file<br>
FILE_0004 - file not save<br>
FILE_0005 - create archive<br>
FILE_0006 - file list in null<br>
FILE_0007 - not found in storage<br>
FILE_0008 - incorrect<br>
FILE_0009 - only jpeg or png or webp<br>
FILE_0010 - Create new scratch file from selection<br>
FILE_0011 - error save image<br>
FILE_0012 - not found bucket<br>
FILE_0013 - not found endpoint<br>
FILE_0014 - not response server api<br>
FILE_0015 - not save s3<br>
FILE_0016 - not found file<br>
FILE_0017 - limit size<br>
FILE_0018 - error chunk combine<br>
FILE_0019 - incorrect file<br>
FILE_0020 - not found name<br>
FILE_0021 - not access to gif<br>
FILE_0022 - limit size anim<br>
FILE_0023 - limit width or height anim<br>
FILE_0024 - disable anim webp<br>
FILE_0025 - is empty<br>
Example: https://storage.lenzaos.com/upload/upload.html

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |
| `sheet_id` | `query` | `string` | No | Хэш листа раздела storage (Только при server=STORAGE) |
| `sticker_id` | `query` | `string` | No | Хэш стикер пака (Только при server=STICKER) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/file/{hash}/voice_to_text`
**Summary**: Получить текст из аудио файла  
**Operation ID**: `c07adba9146377fd1e0012ccdd976f8e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор файла |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (server)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-folder"></a>
## Tag: Folder

### `POST` `/folder`
**Summary**: Добавление папки  
**Operation ID**: `daed5b7c85a0ffdee14bef32fd868111`  

Создает объект папка в чате

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Создать папку с привязкой к чату |
| `title` | `query` | `string` | Yes |  |
| `sort` | `query` | `number` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/folder/{hash}`
**Summary**: Удаление папки  
**Operation ID**: `d3b1ca5f867987a75f82b876f12f082a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/folder/{hash}/sort`
**Summary**: Сортировка  
**Operation ID**: `b775109033dd261506cfa22641e35f5d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `sort` | `query` | `number` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/folder/{hash}/title`
**Summary**: Назначение нового заголовка папки  
**Operation ID**: `2673f55ec999d0702b5b28e0e8431f80`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-gif"></a>
## Tag: Gif

### `GET` `/gif/popular`
**Operation ID**: `7563e4b9a0c4f82ec10c1c9640aa32b1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/gif/recent`
**Operation ID**: `a957678644f376f08927b163fca3965e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 50 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/gif/search`
**Operation ID**: `574965186106abb07ab4f07ed64ab84d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-integration"></a>
## Tag: Integration

### `GET` `/integration`
**Summary**: Список управляемых интеграций  
**Operation ID**: `2750202c9efea4976550b7acd20d4181`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/integration`
**Summary**: Создание интеграция  
**Operation ID**: `c50d2ca3d64b519fd03d1419aa66017f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, name, type, avatar_hash, visibility)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/bot/{user_hash}`
**Summary**: Информация о интеграции по id бота  
**Operation ID**: `a98642931b6a50ebaec0147a65e4260f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/chat/available`
**Summary**: Список чатов в которые можно добавить бота  
**Operation ID**: `5d74390077bd41e434da582a25f5c799`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/chat/{hash}`
**Summary**: Список интеграций чата  
**Operation ID**: `951dc2e3e3c7ecb7f317d4a8e6cc627a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/install`
**Summary**: Установленные  
**Operation ID**: `b291d304418d53701f23672bf24b58f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/integration/install`
**Summary**: Установить  
**Operation ID**: `d477756c2f9c887fd2d79e2b68aa2b5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (user_hash, subject_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/install/available`
**Summary**: Доступно к установке  
**Operation ID**: `22bfd57f98651080d68a7163fae63d84`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/integration/install/user/{user_hash}/chat/{chat_hash}`
**Summary**: Удалить  
**Operation ID**: `92bf1e8772db948f87419ec82a985535`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/integration/{hash}`
**Summary**: Удаление интеграции  
**Operation ID**: `d21b26d25874bdadf823ebd7567d63a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/integration/{hash}`
**Summary**: Редактирование  
**Operation ID**: `4869d7eff619e12471cd997506685373`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, name, login, avatar_hash, external_history_enabled, external_url, external_commands, visibility)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/integration/{hash}`
**Summary**: Редактирование интеграции  
**Operation ID**: `4854e76b972b609bd469b817b75de4a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, name, avatar_hash, external_history_enabled, external_url, external_commands, visibility)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/{hash}/chat`
**Summary**: Список чатов где есть интеграция  
**Operation ID**: `f632faf0f7ec95ac43a8a831273cd8d8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `type` | `query` | Array of `string` | No | Тип чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/integration/{hash}/new_token`
**Summary**: Генерация нового токена  
**Operation ID**: `be0cef89bcea867d9e75a1d5f4a868f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-integration-install"></a>
## Tag: Integration_Install

### `GET` `/integration/install`
**Summary**: Установленные  
**Operation ID**: `b291d304418d53701f23672bf24b58f1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `arena_id` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/integration/install`
**Summary**: Установить  
**Operation ID**: `d477756c2f9c887fd2d79e2b68aa2b5c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (user_hash, subject_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/install/available`
**Summary**: Доступно к установке  
**Operation ID**: `22bfd57f98651080d68a7163fae63d84`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/integration/install/user/{user_hash}/chat/{chat_hash}`
**Summary**: Удалить  
**Operation ID**: `92bf1e8772db948f87419ec82a985535`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `user_hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (chat_id, message, attachments)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/webhook/{token_webhook}/file/server`
**Summary**: Получение ссылки для загрузки файла  
**Operation ID**: `415596223681ad299292bbc19ce44452`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/integration/webhook/{token_webhook}/message/{hash}`
**Summary**: Редактировать сообщение  
**Operation ID**: `74e80afae5a61ec27fd61880fda12849`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (message)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/integration/webhook/{token_webhook}/updates`
**Summary**: Получение событий  
**Operation ID**: `eabd82072e08d327f8c95c7da63c7e2a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `limit` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/integration/webhook/{token_webhook}/updates/{hash}`
**Summary**: Удаление события  
**Operation ID**: `3aba11cdc3b271e460f5c8a447be9566`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `token_webhook` | `path` | `string` | Yes |  |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/link/chat/{hash}/last`
**Summary**: Последние ссылки добавленные в чат  
**Operation ID**: `4e4d37d85d5da432c78975aef07e7c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `limit` | `query` | `integer` | No | Max 10 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/link/{hash}`
**Summary**: Удаление ссылки  
**Operation ID**: `8a44bbd844aedfd1711c2612d7787408`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/location.getCountry`
**Operation ID**: `17c4e0ffd07818d8c26e28d63137e829`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No | Строка поиска |
| `id` | `query` | `string` | No | Идентификатор страны для получения его названия |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login"></a>
## Tag: Login

### `DELETE` `/login`
**Summary**: Выход  
**Operation ID**: `a7940c7ecd4d941d00f7caf3258876f3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login`
**Summary**: Проверка авторизации  
**Operation ID**: `323b87a1bde95b00d7c5e0714ed2b571`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/auth`
**Summary**: Список активных авторизаций  
**Operation ID**: `8ef6734460ceeaedbdb637ac39b7ecba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/auth/token`
**Summary**: Сгенерировать постоянный Token  
**Operation ID**: `9082b80ae48fd902ce9b2b28f97b430e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/login/auth/{hash}`
**Summary**: Отозвать авторизацию  
**Operation ID**: `a354677f360c347054ea6e9a20fde1d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/bridge`
**Summary**: Список связей  
**Operation ID**: `573b18f8214525ad849b586ac5e30289`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/login/bridge/telegram/auth`
**Summary**: Удалить авторизацию  
**Operation ID**: `f4aecef53f52045dd14787416fb90b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/bridge/telegram/auth/2fa`
**Summary**: Отправить 2FA пароль  
**Operation ID**: `7e68d0494c6d52642e7563ba01f2365a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (password, bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/bridge/telegram/auth/qr`
**Summary**: Запросить авторизацию по QR  
**Operation ID**: `9469d664405b84272ecfd3c0d44e977a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/bridge/telegram/auth/qr/status`
**Summary**: Проверить авторизацию по QR  
**Operation ID**: `6d81e525ebd49399c4f0c1254e93f426`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `query` | `string` | Yes | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/code`
**Summary**: 1. Запрос кода по почте  
**Operation ID**: `ca609841107a230bfd4825cb7a7caee1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | No | Почта |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/code`
**Summary**: 2. Подтверждение кода  
**Operation ID**: `4a41e17e1a95de4f46594e0fb4a29b0f`  

В ответ придет хэш код нужный для метода авторизации или регистрации(hash_code) 
        + список доступных профилей пользователя(profile) 
        + список компаний куда можно сделать инвайт(invite)
        (Это настройка каким доменам почты можно сразу создавать себе учетную запись)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (email, code, type)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/company/{hash_code}`
**Summary**: 3. Создать новую компанию  
**Operation ID**: `45cb01252aaeea27d25f028f874fe554`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes | Домен |
| `title` | `query` | `string` | No | Наименование |
| `description` | `query` | `string` | No | Описание |
| `lang` | `query` | `string` | Yes | Язык |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/company/{hash_code}/domain`
**Summary**: Проверка домена на доступность  
**Operation ID**: `3b0700e3f93bf3445534a2922fe61a6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/invite/company/list`
**Summary**: Список доступных приглашений в компанию по вашему email из профиля  
**Operation ID**: `32f8b7aa1bdbf45c2727a6b3d5c4ab8c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/domain/{hash_code}/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда нет токена авторизации)  
**Operation ID**: `2866b111fe438703c7426154143aeb85`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода (метод Put /login/code) |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/domain/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда есть токен авторизации)  
**Operation ID**: `03beaea584f69438eaaaa7d82a4fddca`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code или /invite/company/list) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/invite/{hash_code}/{hash}`
**Summary**: Создает код(ссылку) приглашения если из метода /login/invite/{hash} получен ответ set_user=false  
**Operation ID**: `02f5c49ccfd0eceb2ed968d54133f071`  

Перед использование вызовите метод получение hash_code по почте из раздела Login

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш код из запроса авторизации |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения (поле code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/invite/{hash}`
**Summary**: Информация по ссылке приглашения.  
**Operation ID**: `f338f8a1057d8c9bcc00e144b54ac01d`  

В ответ придет set_user: bool.
Где true обозначает приватную ссылку на 1 пользователя(одноразовая, пользователь уже существует в системе), 
а false публичную ссылку с ограничением на кол-во создаваемых пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/invite/{hash}`
**Summary**: Создание учетной записи на основе приглашения ссылки приглашения. (set_user=true или есть user.hash)  
**Operation ID**: `6373faadfa11f6cd773e861cd5207e0a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `name` | `query` | `string` | No | Имя |
| `surname` | `query` | `string` | No | Фамилия (По умолчанию будет пусто) |
| `nickname` | `query` | `string` | No | Никнейм |
| `login` | `query` | `string` | No | Логин (По умолчанию будет рандом) |
| `avatar_hash` | `query` | `string` | No | Идентификатор аватарки после заливки на сервер |
| `birthday` | `query` | `string` | Yes | example 2022-06-16 |
| `city_id` | `query` | `string` | No | id города по таблице городов |
| `lang` | `query` | `string` | Yes | Язык |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/{hash}/login`
**Summary**: Проверка доступность Login  
**Operation ID**: `098f97ca3d4b25004b527fd3b10c951b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code=) |
| `login` | `query` | `string` | No | Логин |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/list`
**Summary**: Список ваших профилей и приглашений в компании  
**Operation ID**: `426a4b320e3dd64e7bc24bb060932845`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/refresh`
**Summary**: Обновление токена авторизации (Старый будет удален из базы)  
**Operation ID**: `211f0d6df4fd8a9c680348b6aeb751cd`  

Обязательно в заголовке передавать старый токен(который в куках).\nКогда будет refresh, то его тоже нужно будет передавать

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `time` | `query` | `integer` | No | + кол-во секунд к времени жизни |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/user/{hash_code}`
**Summary**: Создание учетной записи  
**Operation ID**: `3ef5efd4b773d54649e6789254e10851`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `lang` | `query` | `string` | Yes | Язык |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/{hash_code}/auth`
**Summary**: 3. Вход под выбранным пользователем  
**Operation ID**: `c203fa27e58be8337b511b1073b79dae`  

Позволяет выполнить вход под выбранным пользователем, возвращает токен авторизации + доп поля. 
        Либо возвращает ошибку ваша учетная запись ожидает выполнение метода приглашения, тогда нужно выполнить методы из раздела Invite

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода |
| `user_hash` | `query` | `string` | Yes | Хэш пользователя |
| `time` | `query` | `integer` | No | + кол-во секунд к времени жизни |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/{hash_code}/domain`
**Summary**: Проверка домена на доступность (Move to GET /login/company/{hash_code}/domain)  
**Operation ID**: `34190e53fd148fea910327692554ec0e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login-auth"></a>
## Tag: Login_Auth

### `GET` `/login/auth`
**Summary**: Список активных авторизаций  
**Operation ID**: `8ef6734460ceeaedbdb637ac39b7ecba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/auth/token`
**Summary**: Сгенерировать постоянный Token  
**Operation ID**: `9082b80ae48fd902ce9b2b28f97b430e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/login/auth/{hash}`
**Summary**: Отозвать авторизацию  
**Operation ID**: `a354677f360c347054ea6e9a20fde1d7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login-bridge"></a>
## Tag: Login_Bridge

### `GET` `/login/bridge`
**Summary**: Список связей  
**Operation ID**: `573b18f8214525ad849b586ac5e30289`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/login/bridge/telegram/auth`
**Summary**: Удалить авторизацию  
**Operation ID**: `f4aecef53f52045dd14787416fb90b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/bridge/telegram/auth/2fa`
**Summary**: Отправить 2FA пароль  
**Operation ID**: `7e68d0494c6d52642e7563ba01f2365a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (password, bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/bridge/telegram/auth/qr`
**Summary**: Запросить авторизацию по QR  
**Operation ID**: `9469d664405b84272ecfd3c0d44e977a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/bridge/telegram/auth/qr/status`
**Summary**: Проверить авторизацию по QR  
**Operation ID**: `6d81e525ebd49399c4f0c1254e93f426`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `bridge_id` | `query` | `string` | Yes | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login-code"></a>
## Tag: Login_Code

### `POST` `/login/code`
**Summary**: 1. Запрос кода по почте  
**Operation ID**: `ca609841107a230bfd4825cb7a7caee1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | No | Почта |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/code`
**Summary**: 2. Подтверждение кода  
**Operation ID**: `4a41e17e1a95de4f46594e0fb4a29b0f`  

В ответ придет хэш код нужный для метода авторизации или регистрации(hash_code) 
        + список доступных профилей пользователя(profile) 
        + список компаний куда можно сделать инвайт(invite)
        (Это настройка каким доменам почты можно сразу создавать себе учетную запись)

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (email, code, type)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login-company"></a>
## Tag: Login_Company

### `POST` `/login/company/{hash_code}`
**Summary**: 3. Создать новую компанию  
**Operation ID**: `45cb01252aaeea27d25f028f874fe554`  

В ответ придет short_link по которому нужно выполнить регистрацию пользователя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes | Домен |
| `title` | `query` | `string` | No | Наименование |
| `description` | `query` | `string` | No | Описание |
| `lang` | `query` | `string` | Yes | Язык |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/company/{hash_code}/domain`
**Summary**: Проверка домена на доступность  
**Operation ID**: `3b0700e3f93bf3445534a2922fe61a6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/{hash_code}/domain`
**Summary**: Проверка домена на доступность (Move to GET /login/company/{hash_code}/domain)  
**Operation ID**: `34190e53fd148fea910327692554ec0e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш после проверки кода |
| `domain` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-login-invite"></a>
## Tag: Login_Invite

### `GET` `/login/invite/company/list`
**Summary**: Список доступных приглашений в компанию по вашему email из профиля  
**Operation ID**: `32f8b7aa1bdbf45c2727a6b3d5c4ab8c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/domain/{hash_code}/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда нет токена авторизации)  
**Operation ID**: `2866b111fe438703c7426154143aeb85`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш проверки кода (метод Put /login/code) |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/domain/{hash}`
**Summary**: Самим создать ссылку приглашения в компанию(если ваш домен почты allowed). В ответ придет short_link как в письме приглашения в компанию (Когда есть токен авторизации)  
**Operation ID**: `03beaea584f69438eaaaa7d82a4fddca`  

В ответ придет short_link

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из раздела invite (метод Put /login/code или /invite/company/list) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/invite/{hash_code}/{hash}`
**Summary**: Создает код(ссылку) приглашения если из метода /login/invite/{hash} получен ответ set_user=false  
**Operation ID**: `02f5c49ccfd0eceb2ed968d54133f071`  

Перед использование вызовите метод получение hash_code по почте из раздела Login

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash_code` | `path` | `string` | Yes | Хэш код из запроса авторизации |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения (поле code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/login/invite/{hash}`
**Summary**: Информация по ссылке приглашения.  
**Operation ID**: `f338f8a1057d8c9bcc00e144b54ac01d`  

В ответ придет set_user: bool.
Где true обозначает приватную ссылку на 1 пользователя(одноразовая, пользователь уже существует в системе), 
а false публичную ссылку с ограничением на кол-во создаваемых пользователей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/login/invite/{hash}`
**Summary**: Создание учетной записи на основе приглашения ссылки приглашения. (set_user=true или есть user.hash)  
**Operation ID**: `6373faadfa11f6cd773e861cd5207e0a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code) |
| `name` | `query` | `string` | No | Имя |
| `surname` | `query` | `string` | No | Фамилия (По умолчанию будет пусто) |
| `nickname` | `query` | `string` | No | Никнейм |
| `login` | `query` | `string` | No | Логин (По умолчанию будет рандом) |
| `avatar_hash` | `query` | `string` | No | Идентификатор аватарки после заливки на сервер |
| `birthday` | `query` | `string` | Yes | example 2022-06-16 |
| `city_id` | `query` | `string` | No | id города по таблице городов |
| `lang` | `query` | `string` | Yes | Язык |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/login/invite/{hash}/login`
**Summary**: Проверка доступность Login  
**Operation ID**: `098f97ca3d4b25004b527fd3b10c951b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш из ссылки приглашения(поле code=) |
| `login` | `query` | `string` | No | Логин |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-message"></a>
## Tag: Message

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message`
**Summary**: Список сообщений по чату  
**Operation ID**: `807a0cef79590ca3f9273f73eb9db7f2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Идентификатор чата |
| `limit` | `query` | `integer` | No | Кол-во сообщений |
| `sort` | `query` | `string` | No | Sorting |
| `date` | `query` | `integer` | Yes | Метка UTC секунды |
| `only_update` | `query` | `boolean` | No | Сделать выборку по дате обновления |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message`
**Summary**: Создать сообщение  
**Operation ID**: `e8c216ac24c5d47ea1a844707c95df1f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (id, tmp_key, message_tmp_key , content, links[], subject_hash, send_to_chat, send_to_chat_hash , voice_id, voice, waveform, attachments, tags, bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/alpha/unread`
**Summary**: Список message_id которые ожидают прочитки  
**Operation ID**: `afffc3e2dc5a9946c23b4c2a1c284d9c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/attachment/{attachment_hash}/forward/{subject_hash}`
**Summary**: Переслать файл из сообщения в другой чат  
**Operation ID**: `fee9d318124115ac2640290203b5a50a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `attachment_hash` | `path` | `string` | Yes | Идентификатор файла который переслать |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата куда переслать |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/chat/{hash}/pin`
**Operation ID**: `5b896dc282639268c4d7187c07504144`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/count/from_to`
**Operation ID**: `c7931a9df9f6e2308513d712fcfec39c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `query` | `string` | Yes | Идентификатор чата |
| `from` | `query` | `integer` | Yes |  |
| `to` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/list`
**Summary**: Список сообщений для company.type="TYPE_1"  
**Operation ID**: `517c11f5be8bc8637d0a7964eb12c4a3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `limit` | `query` | `integer` | No | Кол-во сообщений |
| `sort` | `query` | `string` | No | Sorting |
| `date` | `query` | `integer` | Yes | Метка UTC секунды |
| `only_unread` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/read`
**Summary**: Получаем информацию о прочтении  
**Operation ID**: `04874a5bd00865df10d1aefc70bf9408`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/read/reactions`
**Summary**: Прочитать все реакции у сообщений  
**Operation ID**: `516dcca73dbdc0d0ea70fe3ca912c628`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/received`
**Summary**: Получить сообщение  
**Operation ID**: `33f4b5adbbb78f09caa7ea5caba5f0a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Прочитать определенные сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/scheduled`
**Operation ID**: `9fe7dd3b2326d22824cba0c5e4588f26`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 1000 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/scheduled`
**Operation ID**: `28fb788459edd9aed707a27a92d32a9e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (subject_hash, message, send_at, attachments, draft)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/message/scheduled/{hash}`
**Operation ID**: `23af37377d69de0c6cbd1623438e2c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/scheduled/{hash}`
**Operation ID**: `e0fb0a54da9611dd526c8a5ddcc95364`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (message, send_at, attachments)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/scheduled/{hash}/send`
**Operation ID**: `70a3b691922c81dcaf586477ae4d555d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/unread`
**Summary**: Список непрочитанных  
**Operation ID**: `ffe884ccfff8ce88eb61ca30ab22c780`  

Все чаты + тредсы где есть новые сообщения. В каждом чате/тредсе первое новое сообщение + 20 до него и 20 после него

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}`
**Operation ID**: `222ff7da93cdf32d540cb9d4485756a4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/message/{hash}`
**Summary**: Изменить сообщение  
**Operation ID**: `a65ce5af5b591b8ff340b65684be723c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (content, attachments)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/{hash}`
**Summary**: Изменить сообщение  
**Operation ID**: `de56f12189c372dba785524521b5def1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (content)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/message/{hash}/cancel`
**Summary**: Отменить отправленное сообщение в приделах 12 часов времени. Может отменить создатель, админ чата, овнер чата (овнер и админ 72 часа)  
**Operation ID**: `d9cfab2d271c71b3e86a060f41609ac6`  

Событие message-cancel в канал chat

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}/current`
**Summary**: Предыдущие 15 + Выбранное + Следующие 15 сообщений  
**Operation ID**: `e8f2dc30be825250e0d72956ddce4a47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Кол-во сообщений до и после (Min 1, Max 30) |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}/history`
**Operation ID**: `5fcff75aae5ed09a1ac3e9d81c7cf3af`  

История изменений

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/{hash}/link`
**Summary**: Добавление ссылок в сообщение  
**Operation ID**: `5e62c7b8d5f94f9d4a984be387ae8987`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `integer` | Yes | Идентификатор сообщения |
| `links` | `query` | Array of `string` | Yes | Список линков (uuid) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/{hash}/listened`
**Summary**: Отметка сообщения как прослушанное  
**Operation ID**: `87458dc8ee1a0e04d503de3ac57b9adc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}/next`
**Summary**: Следующие n сообщений  
**Operation ID**: `df4f4ede00c8c885b35c3bef2680f5ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Max 100 |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/message/{hash}/pin`
**Operation ID**: `f557524d918057af9ee00d1960dd4320`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/{hash}/pin`
**Operation ID**: `6151bf7f49f866966a614b6f8ffba30c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}/prev`
**Summary**: Предыдущие n сообщений  
**Operation ID**: `2437798bdbbb7c4a221f87ac97f0fc9d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `limit` | `query` | `integer` | No | Max 100 |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/message/{hash}/reaction`
**Summary**: Удалить реакцию  
**Operation ID**: `e963f1be14262cb7c6c8000410c29886`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `name` | `query` | `string` | Yes | Наименование эмодзи (нижний регистр/пробелы заменяем на _) https://unicode.org/emoji/charts/full-emoji-list.html |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/{hash}/read/mention`
**Summary**: Прочитать меншен у сообщения  
**Operation ID**: `d82ee1c4f6cb4e60c23a0a28ee3fa4d2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/{hash}/read/reactions`
**Summary**: Прочитать все реакции у сообщения  
**Operation ID**: `5c2f1e0a39b826296bcca9b0cf059728`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/{hash}/report`
**Summary**: Репорт на сообщение  
**Operation ID**: `cc600e141431c54498e3e4b5cfac6a31`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `reason` | `query` | `string` | Yes |  |
| `comment` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{hash}/who_read`
**Summary**: Информация о тех кто прочитал сообщение  
**Operation ID**: `04f9b069b6288c040e0d46a348bffdb2`  

#read

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/{message_hash}/forward/{subject_hash}`
**Summary**: Переслать сообщение в другой чат  
**Operation ID**: `8be0e93743e0e7387bb94036256e42fc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `message_hash` | `path` | `string` | Yes | Идентификатор сообщения который переслать |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата куда переслать |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/message/{subject_hash}/list`
**Summary**: Список сообщений по чату  
**Operation ID**: `2b90153da3a1b1d1ae7285c1bc0ebbdb`  

По умолчанию возвращает первое непрочитанное сообщение 30 до и 30 после сообщений. Либо просто возвращает 30 последних сообщений.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `subject_hash` | `path` | `string` | Yes | Идентификатор чата |
| `bridge_id` | `query` | `string` | No | Идентификатор связи |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/scheduled`
**Operation ID**: `28fb788459edd9aed707a27a92d32a9e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (subject_hash, message, send_at, attachments, draft)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/message/scheduled/{hash}`
**Operation ID**: `23af37377d69de0c6cbd1623438e2c5b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/message/scheduled/{hash}`
**Operation ID**: `e0fb0a54da9611dd526c8a5ddcc95364`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (message, send_at, attachments)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message/scheduled/{hash}/send`
**Operation ID**: `70a3b691922c81dcaf586477ae4d555d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-moderation"></a>
## Tag: Moderation

### `POST` `/moderation/verdict`
**Summary**: Приём вердикта асинхронной ML-модерации токсичности  
**Operation ID**: `036dd8c8320e7c65673d7a8c3a35f481`  

Внутренний callback от ML-воркера (Stage 2, асинхронная модерация токсичности). Аутентификация по общему секрету в заголовке X-Moderation-Secret. При токсичном вердикте сообщение скрывается постфактум.

#### Request Body
- Content-Type: `application/json`
  Schema: Object (message_hash, toxic, reason, score)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-notice"></a>
## Tag: Notice

### `GET` `/notice`
**Summary**: Список оповещений  
**Operation ID**: `0a827285abc364eef87f11301621dde5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/notice`
**Summary**: Добавление оповещения  
**Operation ID**: `bfeb09b23c31880039423a65fcd69572`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (description, date, tmp_key, is_important)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/notice/{hash}`
**Summary**: Отмена оповещения  
**Operation ID**: `fee506acef544434583b64c318253068`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/notice/{hash}`
**Summary**: Получение оповещения  
**Operation ID**: `2a92a51fda87e6eac902753751841751`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/notice/{hash}`
**Summary**: Редактировать  
**Operation ID**: `d722dd45c5c10f4cf2fe697e597bf409`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `description` | `query` | `string` | No |  |
| `date` | `query` | `integer` | No | Дата начала (timestamp) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/notice/{hash}/finish`
**Summary**: Завершить оповещения  
**Operation ID**: `76ae71a25f263ae000a53f74be8e2ca8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-pay"></a>
## Tag: Pay

### `GET` `/pay/company`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `d566285b424fdf52a0eb07b3d69e7326`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/document`
**Summary**: Список документов (счета/акты)  
**Operation ID**: `4a90709414f670615f1eac6ac7c18b50`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (server)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/inn/search`
**Summary**: Поиск компании по инн  
**Operation ID**: `ee9a196fa5e34c7f6f358a2970f88c74`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `inn` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `da968aa43d511d7e153a7f32264a06e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `promo_discount` | `query` | `string` | No | Промокод |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment`
**Summary**: Создание оплаты  
**Operation ID**: `4419d2f71503a5f607b0948ea61c16c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (period, test, bill, count_user, promo_discount)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `440ed736b6f1bc270c76496c5f7dfe30`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `0a6a0a845ab7ab6ef781ca58bac2f1dd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (test)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment/method/bill`
**Summary**: Создание метода оплаты  
**Operation ID**: `5bd25e6e3fd805bb17bfa327e614a5a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, inn, kpp, ogrn, management, address)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `17ec4f4441a3ac957fb97b9f66bae296`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `750f58605ca6e81e82bbd57844794920`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/payment/method/{hash}/edo`
**Summary**: Удалить отметку edo  
**Operation ID**: `5b9b25adb898ee5c67fc6774fcd5081e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/payment/method/{hash}/edo`
**Summary**: Поставить отметку edo  
**Operation ID**: `b837aaabf07df10ddd404e394999627c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (edo)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `d0935661f7f463c04679602a853c9c86`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `cb04ef43bf0e462d173d71743f60653b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `0271a31886153d9fe08182637dddae6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `83b468b1dc72e549f84215fd0ddb1dcb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `51a5a934b0711b365e79d70d19599068`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `5d84cfc190603ccdd6de7eb0b4b08061`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `d1a238fc771b8e6dc1435419dee76550`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/user/payment`
**Summary**: Создание оплаты  
**Operation ID**: `2061cc45e9d1427c9ce9163de7a503f5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (period)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `24b7341fbd530a1dc388b5c84b32a858`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/user/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `20a0bbbc7a5a748316ec9302f0b044c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (test)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `68ddea059417079d5f96efd86d620477`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/user/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `3a01dcb16e5cd32753396f5384bc8b12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `1a48415443b57e41619c0662dc43d2cd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/user/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `57e3e717238b8b8a6551d06ca2d4aaef`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `23d66348926b2cc337ddf47df68b9d05`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `c07dcef097318b526f8382cf79ce9a8a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `45f4fadad174106f0d8e88fbff8756b4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/webhook`
**Summary**: Оповещение об оплате от кассы (Служебный метод!)  
**Operation ID**: `996b7a156a990eb45a7d8fb6d7db63a1`  

Оповещение об оплате от кассы

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-pay-company"></a>
## Tag: Pay_Company

### `GET` `/pay/company`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `d566285b424fdf52a0eb07b3d69e7326`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/document`
**Summary**: Список документов (счета/акты)  
**Operation ID**: `4a90709414f670615f1eac6ac7c18b50`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/document/{hash}/copy`
**Summary**: Копировать документ в другое хранилище s3  
**Operation ID**: `810999cddf195095991c099b9392fc52`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш документа |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (server)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/inn/search`
**Summary**: Поиск компании по инн  
**Operation ID**: `ee9a196fa5e34c7f6f358a2970f88c74`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `inn` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `da968aa43d511d7e153a7f32264a06e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `promo_discount` | `query` | `string` | No | Промокод |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment`
**Summary**: Создание оплаты  
**Operation ID**: `4419d2f71503a5f607b0948ea61c16c8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (period, test, bill, count_user, promo_discount)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `440ed736b6f1bc270c76496c5f7dfe30`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `0a6a0a845ab7ab6ef781ca58bac2f1dd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (test)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/company/payment/method/bill`
**Summary**: Создание метода оплаты  
**Operation ID**: `5bd25e6e3fd805bb17bfa327e614a5a2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, inn, kpp, ogrn, management, address)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `17ec4f4441a3ac957fb97b9f66bae296`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `750f58605ca6e81e82bbd57844794920`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/payment/method/{hash}/edo`
**Summary**: Удалить отметку edo  
**Operation ID**: `5b9b25adb898ee5c67fc6774fcd5081e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/payment/method/{hash}/edo`
**Summary**: Поставить отметку edo  
**Operation ID**: `b837aaabf07df10ddd404e394999627c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (edo)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `d0935661f7f463c04679602a853c9c86`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/company/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `cb04ef43bf0e462d173d71743f60653b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/company/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `0271a31886153d9fe08182637dddae6e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `83b468b1dc72e549f84215fd0ddb1dcb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/company/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `51a5a934b0711b365e79d70d19599068`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-pay-user"></a>
## Tag: Pay_User

### `GET` `/pay/user`
**Summary**: Информация о текущем тарифе и остатке  
**Operation ID**: `5d84cfc190603ccdd6de7eb0b4b08061`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/payment`
**Summary**: Расчет стоимости  
**Operation ID**: `d1a238fc771b8e6dc1435419dee76550`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/user/payment`
**Summary**: Создание оплаты  
**Operation ID**: `2061cc45e9d1427c9ce9163de7a503f5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (period)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/payment/method`
**Summary**: Список методов оплаты  
**Operation ID**: `24b7341fbd530a1dc388b5c84b32a858`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/pay/user/payment/method`
**Summary**: Привязать новую оплату  
**Operation ID**: `20a0bbbc7a5a748316ec9302f0b044c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (test)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/payment/method/{hash}`
**Summary**: Удалить метод оплаты  
**Operation ID**: `68ddea059417079d5f96efd86d620477`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/user/payment/method/{hash}/active`
**Summary**: Поставить метод активным  
**Operation ID**: `3a01dcb16e5cd32753396f5384bc8b12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/subscription`
**Summary**: Отменить авто списание (При условии его наличия)  
**Operation ID**: `1a48415443b57e41619c0662dc43d2cd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/pay/user/subscription`
**Summary**: Включить авто списание (При условии наличия для этого реквизитов)  
**Operation ID**: `57e3e717238b8b8a6551d06ca2d4aaef`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/pay/user/tariff`
**Summary**: Изменить тариф на FREE  
**Operation ID**: `23d66348926b2cc337ddf47df68b9d05`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/transaction`
**Summary**: Затраты/Приходы с группировкой по году-месяцу  
**Operation ID**: `c07dcef097318b526f8382cf79ce9a8a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/pay/user/transaction/{year}/{month}`
**Summary**: Список транзакций за выбранный год-месяц  
**Operation ID**: `45f4fadad174106f0d8e88fbff8756b4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `year` | `path` | `integer` | Yes | Год |
| `month` | `path` | `integer` | Yes | Месяц |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile.set`
**Operation ID**: `a83f8681200d04ffa5a8dc4fae39b833`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name, surname, avatar_id, about, birthday, social_networks, who_see_birthday, who_see_phone, who_see_email, who_see_location)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile.setAbout`
**Summary**: Информация о себе  
**Operation ID**: `ea581045fb0e9be1f21a82907266e17c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `content` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile.setBirthday`
**Operation ID**: `ecd74e43d6bd5085e1611bed824db4b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `string` | No | example 2022-06-16 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile.setEmail`
**Summary**: Email assignments  
**Operation ID**: `6e30a94eb82aba868bc4468d4225506f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | Yes |  |
| `code` | `query` | `integer` | No | confirmation code after request |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile.setSocialNetworks`
**Operation ID**: `baac640705757c90c668f14de43ee927`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item` | `query` | `string` | No | {"facebook":"","instagram":"","linkedIn":""} |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/profile/account`
**Summary**: List my all account from email  
**Operation ID**: `12adfc6e18167a31b3505e9b57aa06b4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/profile/avatar/{hash}`
**Summary**: Удалить аватарку  
**Operation ID**: `29c0ac39ced110e5be9fbba5372dca20`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/avatar/{hash}`
**Summary**: Добавить аватарку в профиль  
**Operation ID**: `4fdbdb97f9847068f2b6caa9a5ee10c0`  

Перед загрузкой аватарки получите URL адрес сервера и загрузите туда файл.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/avatar/{hash}`
**Summary**: Установка активной аватарки если она уже была загружена  
**Operation ID**: `07ba93fa7795c224f6843fcf27b813b0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор аватарки после метода загрузки |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/birthday/visible`
**Summary**: Изменить видимость даты рождения  
**Operation ID**: `d2446b049f545d9caed587b86828eee3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_see` | `query` | `Ref: Types-User-Who-See-Birthday` | Yes | Кто может видеть дату рождения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/call/who_can`
**Summary**: Настройка кто может вам звонить и приглашать в звонок  
**Operation ID**: `8dd174650072fb908653a24ffce1c128`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who` | `query` | `Ref: Types-User-Who-Can-Call-You` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/city`
**Summary**: Установить город  
**Operation ID**: `03c91c59efa12f97d5bf121c3e099a98`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | UUID города из метода список городов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/city/manual`
**Summary**: Установить город вручную  
**Operation ID**: `52762b0b95477bdb85a00ffa74df766b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/profile/count_unread`
**Summary**: Кол-во новых сообщений  
**Operation ID**: `08ea7b46a07dd2e59f4d65d49ad85c68`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `info` | `query` | `boolean` | No | Полная информация |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/delete/confirm`
**Summary**: Подтвердить удаление аккаунта  
**Operation ID**: `f020418fe5d0813f4abf485a4d3c76fc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (code)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/delete/request`
**Summary**: Запросить удаление аккаунта  
**Operation ID**: `c1b3358c73c54d104122a74321f32f96`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/profile/emoji_status`
**Summary**: Удаление текущего статуса  
**Operation ID**: `30bb9dacff652e3d48e5e6849a69cb74`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/profile/emoji_status`
**Summary**: Список базовых статусов + recent  
**Operation ID**: `08db416d6aca4a572530dc3b3c2ff0ac`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/emoji_status`
**Summary**: Установить новый статус  
**Operation ID**: `6a7549d6e0c593ea463530e4f646f69a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (key, emoji, title, time, time_type, emoji_path)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/greetings_video_viewed/mobile`
**Operation ID**: `ec62a626c803eeeeae26366c46d93be0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/greetings_video_viewed/web`
**Operation ID**: `963a8f7aec187178cde1fd9b1cb36a4d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/job_position`
**Summary**: Редактирование должности  
**Operation ID**: `6b4777fba8a82d9a000212c61b9fda12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (content)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/login`
**Summary**: Сменить логин пользователя  
**Operation ID**: `ca956a8562d2037d2ce5f225c5caeb14`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/nickname`
**Operation ID**: `495ef037213c7f981c243b8835b2d139`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/offline_mode`
**Summary**: Установить offline_mode  
**Operation ID**: `f82d9ebde1afd609e25b6583c886c2ad`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (value)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/onboarding`
**Summary**: Установить настройки onboarding  
**Operation ID**: `29e25b1092cda8c7154d2e909cdcaff6`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (web, mobile, greetings_video_web, greetings_video_mobile, boosted, hint_voice, hint_text)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/onboarding/boosted`
**Operation ID**: `8e9b9cde2fa5de71871e7d5187386a3e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/onboarding/mobile`
**Operation ID**: `793ec4e8a46193906a675579f5a56359`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/onboarding/web`
**Operation ID**: `409c3eb87ef31cf1ed3aa472771109a4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/profile/pause_notifications_before`
**Summary**: Удалить pause_notifications_before  
**Operation ID**: `ed57e1ed0757bcb9f9cb1912b321a2e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/pause_notifications_before`
**Summary**: Установить pause_notifications_before  
**Operation ID**: `1367a00706c9dba1eb26830ba559db01`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (type, time)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/pause_notifications_custom`
**Summary**: Установить pause_notifications_custom  
**Operation ID**: `fc5efd3f79fe116eda424be473b7f496`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (type, items)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/phone`
**Summary**: Set phone  
**Operation ID**: `afb5a24d0a477835146168be33e0db88`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `phone` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/phone/visible`
**Operation ID**: `7366bfad3952f7c2e407c4aca5e7f995`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who_see` | `query` | `Ref: Types-User-Who-See-Phone` | Yes | Кто может видеть номер телефона |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/search/visible`
**Operation ID**: `aabf918a5236aef9ed826924049476c4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-User-Global-Search` | Yes | Отображение в поиске |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/advanced`
**Summary**: Установить настройку advanced  
**Operation ID**: `e6f24283a342a723372f1f30e4841906`  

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/home/hide_private_chats`
**Operation ID**: `126d2b49afedc6042fc70fca881d445a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/home/preview`
**Operation ID**: `7a4ad2c57565b8ee462116c70e0bfe22`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/home/show_counter_icon`
**Operation ID**: `b6246f92358812ea98f0bb41ded1bbae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/home/sort`
**Summary**: Изменение сортировки главной страницы  
**Operation ID**: `50110a68d36ccafa39947d344bae7bdf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Home-Sort` | Yes | Значение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/home/sort_unread_to_up`
**Operation ID**: `f5ab24d709bf4baf92c7de03934c6018`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/mobile/chat/file`
**Operation ID**: `3dc1f95b5056746ec5645bb7ec70607d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `multithreaded_upload` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/mobile/chat/list/view`
**Operation ID**: `9724948c16cb6bc3d8a65c14cd3715f4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-View` | Yes | Вид отображения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/mobile/chat/message/view`
**Operation ID**: `b9c7e6d3bea93621e985202bf13abdbc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-Message-View` | No | Вид отображения |
| `narrow_feed` | `query` | `boolean` | No | Узкая лента |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/mobile/chat/show_as_button`
**Operation ID**: `377268a6543baa2c51d93f57841852db`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/mobile/theme`
**Summary**: Установить настройки в блоке mobile.theme  
**Operation ID**: `ea4cad00d81305afe316ae89c8cb97ac`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (auto, name, mode, custom_theme, window_gradient)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/activity/counter_application`
**Summary**: Установить настройку notification.activity.counter_application  
**Operation ID**: `980bf44129a5ad71a1bdb6bdb930a1e5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/activity/counter_reaction`
**Summary**: Установить настройку notification.activity.counter_reaction  
**Operation ID**: `a1723e2a28a60224d64769f66ffdfcfa`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/activity/counter_thread`
**Summary**: Установить настройку notification.activity.counter_thread  
**Operation ID**: `3b943cd04fe19cfcf639834b1723da9a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/chat`
**Summary**: Установить настройку notification.chat  
**Operation ID**: `0923a88a789a4601573e27e93445aae9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `preview` | `query` | `boolean` | No |  |
| `is_sound_disabled` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/chat/sound`
**Operation ID**: `bf5620e5e2e63f2ef9a57a5cbe5fd24f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sound` | `query` | `Ref: Types-Chat-Notification-Sound` | Yes | Наименование звука |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/notification/counters`
**Operation ID**: `ff917060174cc00e277a842103e4e9c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (personal, channels, projects, events)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/is_desktop`
**Summary**: Установить настройку notification.is_desktop  
**Operation ID**: `ad56b369f86be19711293e4c15505985`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/is_mobile`
**Summary**: Установить настройку notification.is_mobile  
**Operation ID**: `e0bb84a3c062e5282cbacf267a357a5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/only`
**Summary**: Установить настройку notification.only  
**Operation ID**: `e64bb7a580e85b13145853fa53d704ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `Ref: Types-Profile-Settings-Notification-Only` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/outcoming_sound`
**Summary**: Установить настройку notification.outcoming_sound  
**Operation ID**: `9063a327a2f316e533476ed4e9e57b80`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/notification/work/counter`
**Summary**: Установить настройку notification.work.counter  
**Operation ID**: `506ae27b499b3c0c2ed42b4f0e9347f0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/privacy_settings`
**Summary**: Установить настройки privacy_settings  
**Operation ID**: `494e552b4cbcf62ac47cd6bf61ad495d`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (who_can_call_you, who_see_location, who_can_dm, who_see_phone, who_see_birthday, who_see_email)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/private/sort`
**Summary**: Изменение сортировки личной страницы  
**Operation ID**: `5a75a21bd2ee0a88d0e4d294562d07c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Private-Sort` | Yes | Значение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/red_dot`
**Summary**: Установить настройку red_dot  
**Operation ID**: `34cbb6253344e681fb0187a63c8e8815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/show`
**Operation ID**: `e3b07ddc57a365b092d41e962123e486`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Show` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/sidebar`
**Operation ID**: `41265efedfe94d909a7c2f232c7de584`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (unread, unread_count, draft, thread, thread_count, archive, active_thread, pin_system_folders)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/sidebar`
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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/sort`
**Operation ID**: `2dcfce3090d4cb92e111fedc33c2eb79`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-Sort` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/sound_scheme`
**Operation ID**: `84184152a83c010dbccdd9e99132b8ba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `Ref: Types-Profile-Settings-SoundScheme` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/theme/auto`
**Summary**: Установить настройку theme.auto  
**Operation ID**: `448bca187c439c8d185708d0856ff02f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `value` | `query` | `boolean` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/theme/mode`
**Summary**: Установить настройку theme.mode  
**Operation ID**: `65582f4c07217338ae6412590e9432dd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `mode` | `query` | `Ref: Types-Theme-Mode` | Yes | Модификация |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/theme/name`
**Summary**: Установить настройку theme.name  
**Operation ID**: `92c82d59b6d67afc7a70a9bdf346620e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device` | `query` | `Ref: Types-Profile-Settings-Device` | Yes | Устройство |
| `name` | `query` | `Ref: Types-Theme-Name` | Yes | Наименование темы |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/voice_video`
**Summary**: Установить настройки voice_video  
**Operation ID**: `3e5ff4c7b8de7e6101dfb1a4dc1e33fd`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (channel[auto_connect], input_mode, input_sound_activation, input_sound_deactivation, input_hot_key, audio_noise_reduction, audio_auto_sound_control, camera_preview, screen_cast_auto_view, voice_room_auto_connect, voice_room_micro_mute, call_pin_member, call_bg_card, call_sound_exit, p2p_end_if_one_member, pip_mode, call_ui_auto_hide)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/voice_video/channel/auto_connect`
**Summary**: Установить настройку voice_video.channel.auto_connect  
**Operation ID**: `8d92eccd8160c6635c3d361f097e672e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/web/chat/file`
**Operation ID**: `9291712bd5eefcb3ba66a3b6930fc7c1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `multithreaded_upload` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/web/chat/list/settings`
**Operation ID**: `f196f07cf5fdeb2652231fed10005d54`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-Settings-View` | Yes | Вид отображения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/web/chat/list/view`
**Operation ID**: `d9377bd756c06ad1475c28898a1f1b81`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-List-View` | Yes | Вид отображения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/web/chat/message/view`
**Operation ID**: `dcbe82f8779f6d3807cb9a74b791dd02`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `view` | `query` | `Ref: Types-Chat-Message-View` | No | Вид отображения |
| `narrow_feed` | `query` | `boolean` | No | Узкая лента |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/settings/web/chat/show_as_button`
**Operation ID**: `b8c70435e37354f3d47be321121d5503`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/web/theme`
**Summary**: Установить настройки в блоке web.theme  
**Operation ID**: `b6baa332bceb2b4d5a9f3d91e51a3327`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (auto, name, mode, contrast_mode, darker_sidebar, custom_theme, window_gradient)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/time12hour`
**Summary**: Установить время формата 12 часов  
**Operation ID**: `1669805803f3ba71640cd126f8f5d4ce`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No | Формат 12 часов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/timezone`
**Summary**: Установить таймзону  
**Operation ID**: `2c9b7e9cb9ba4137531bdaf6eb8ba3f7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Example Europe/Moscow |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/timezone/manual`
**Summary**: Установить таймзону вручную  
**Operation ID**: `14a205b70bd66b2892e0879fbed629e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `boolean` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/profile/valid/email`
**Summary**: Запрос кода подтверждения почты  
**Operation ID**: `bf2e2b33ec95a82518a3679d38d54f25`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/valid/email`
**Summary**: Ввод кода подтверждения почты  
**Operation ID**: `d732f07007172a6ce31ad3cd2969704e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/profile/valid/phone`
**Summary**: Запрос кода подтверждения телефона  
**Operation ID**: `208ffa6971e85419600b7e129d52db83`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/profile/valid/phone`
**Summary**: Ввод кода подтверждения телефона  
**Operation ID**: `9fff5f7c6e252ef13092d62a447c347f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `code` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/profile/write/who_can`
**Summary**: Настройка кто может вам писать  
**Operation ID**: `1ca2f0141f5f5f94104a836450aa003d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `who` | `query` | `Ref: Types-User-Who-Can-Write-You` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-profile-settings"></a>
## Tag: Profile_Settings

### `PATCH` `/profile/settings/mobile/theme`
**Summary**: Установить настройки в блоке mobile.theme  
**Operation ID**: `ea4cad00d81305afe316ae89c8cb97ac`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (auto, name, mode, custom_theme, window_gradient)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/notification/counters`
**Operation ID**: `ff917060174cc00e277a842103e4e9c9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (personal, channels, projects, events)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/privacy_settings`
**Summary**: Установить настройки privacy_settings  
**Operation ID**: `494e552b4cbcf62ac47cd6bf61ad495d`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (who_can_call_you, who_see_location, who_can_dm, who_see_phone, who_see_birthday, who_see_email)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/sidebar`
**Operation ID**: `41265efedfe94d909a7c2f232c7de584`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (unread, unread_count, draft, thread, thread_count, archive, active_thread, pin_system_folders)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/voice_video`
**Summary**: Установить настройки voice_video  
**Operation ID**: `3e5ff4c7b8de7e6101dfb1a4dc1e33fd`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (channel[auto_connect], input_mode, input_sound_activation, input_sound_deactivation, input_hot_key, audio_noise_reduction, audio_auto_sound_control, camera_preview, screen_cast_auto_view, voice_room_auto_connect, voice_room_micro_mute, call_pin_member, call_bg_card, call_sound_exit, p2p_end_if_one_member, pip_mode, call_ui_auto_hide)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/profile/settings/web/theme`
**Summary**: Установить настройки в блоке web.theme  
**Operation ID**: `b6baa332bceb2b4d5a9f3d91e51a3327`  

Если параметр не предавать он будет пропущен

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (auto, name, mode, contrast_mode, darker_sidebar, custom_theme, window_gradient)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-push"></a>
## Tag: Push

### `POST` `/push/apns`
**Summary**: Установить push токен устройства для отправки notification  
**Operation ID**: `e40c17f002db2ca8d36e3308143859ca`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый apple |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/push/apns_voip`
**Operation ID**: `4381338ace367b068522d7bc54703737`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый apple |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/push/fcm`
**Summary**: Установить push токен устройства для отправки notification  
**Operation ID**: `6f55e5c069164a033a4a7ded63cf17d1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `value` | `query` | `string` | Yes | Идентификатор предоставляемый firebase |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/push/received/{device_id}`
**Operation ID**: `282d4bb7358c0d477a70cbe14ea3a819`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `device_id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-search"></a>
## Tag: Search

### `GET` `/search`
**Summary**: Глобальный поиск  
**Operation ID**: `f46f300a35dca200b15803d68b76c42f`  

Поиск осуществляться с конвертаций раскладки

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | Yes | Строка поиска |
| `offset` | `query` | `integer` | No | (Доступен при type != ALL) |
| `limit` | `query` | `integer` | No | Max 50 (Доступен при type != ALL) |
| `type` | `query` | `Ref: Types-Search-Type` | Yes | Тип данных (При ALL возвращает только 5 записей каждой сущности)(MESSAGE_OTHER возвращает сообщения к которым есть доступ, но в чате не участник. В данный момент это только Ентепрайз каналы) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/search/chat/{hash}`
**Summary**: Поиск по чату  
**Operation ID**: `8e0cf4983c200819e67cc07cbd8bdb97`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор чата |
| `s` | `query` | `string` | Yes | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-section"></a>
## Tag: Section

### `GET` `/section`
**Summary**: Список секций  
**Operation ID**: `bb3e11d170d8f1e4389bca13c03e8542`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/section`
**Summary**: Добавление секции  
**Operation ID**: `f434ce60757cddd7d44815d18fcc70e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `query` | `string` | No | Наименование секции |
| `position` | `query` | `number` | No | Сортировка относительно других секций |
| `sort` | `query` | Object | No | Тип сортировки |
| `show` | `query` | Object | No | Отображение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/section`
**Summary**: Настройки для всех секций  
**Operation ID**: `b831ad20a0149dc6c9a6125cf45352cb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sort` | `query` | `Ref: Types-Section-Sort` | No | Тип сортировки |
| `show` | `query` | `Ref: Types-Section-Show` | No | Отображение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/section/chat/{hash_subject}`
**Summary**: Удалить секцию у чата (Будет назначение базовый секции)  
**Operation ID**: `6a9b854716f0d059403277ea51bb103b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/section/default`
**Summary**: Сбросить настройки секций  
**Operation ID**: `b0629bba429c59c36f59420a51631ec1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sort_default` | `query` | `boolean` | No | Выставить сортировку по умолчанию |
| `show_default` | `query` | `boolean` | No | Выставить просмотр по умолчанию |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/section/{hash}`
**Summary**: Удаление секции  
**Operation ID**: `3497114d22183db4a20853de47b58371`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/section/{hash}`
**Summary**: Получение секции  
**Operation ID**: `9276177d20b3ebda6388e9e660ab4911`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/section/{hash}`
**Summary**: Редактировать  
**Operation ID**: `2f96cd6a0e3b72ff29395598cf38de0c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `title` | `query` | `string` | No |  |
| `position` | `query` | `number` | No |  |
| `sort` | `query` | `Ref: Types-Section-Sort` | No | Тип сортировки |
| `show` | `query` | `Ref: Types-Section-Show` | No | Отображение |
| `sort_default` | `query` | `boolean` | No | Выставить сортировку по умолчанию |
| `show_default` | `query` | `boolean` | No | Выставить просмотр по умолчанию |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/section/{hash}/{hash_subject}`
**Summary**: Назначить секцию на чат  
**Operation ID**: `585cc5b177d7324b9980292da6a6f5f4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `hash_subject` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-sso"></a>
## Tag: Sso

### `GET` `/sso`
**Summary**: Список  
**Operation ID**: `7f5ef64a9cd5b5ab3d710a084597c194`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/sso`
**Summary**: Создать  
**Operation ID**: `96f143edee72466770484217aececaba`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, type, email_domains, enable_user_creation, client_id, client_secret, discovery_url)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `GET` `/sso/callback`
**Summary**: Обратный вызов  
**Operation ID**: `2cd27a057512444079478b9c9dadf63f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `state` | `query` | `string` | Yes | CSRF |
| `code` | `query` | `string` | Yes | Код |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `GET` `/sso/login`
**Summary**: Список SSO по почте  
**Operation ID**: `8226b199fa97f2e38e1fb10cb4ddd465`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `email` | `query` | `string` | No | Почта |
| `domain` | `query` | `string` | No | Домен |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `GET` `/sso/status/{hash}`
**Summary**: Проверка запроса  
**Operation ID**: `fe5cf4a6e22ab2a3e875668663385565`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/sso/{hash}`
**Summary**: Удалить  
**Operation ID**: `72b68eb49d06e1306903d6ceb6684b07`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `GET` `/sso/{hash}`
**Summary**: Получить  
**Operation ID**: `dce6bbc2fd0494a6fa21535f7cfe40bb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `PATCH` `/sso/{hash}`
**Summary**: Изменить  
**Operation ID**: `04588d5d1cf0a2b38818718f35af8ad2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, status, email_domains, enable_user_creation, client_id, client_secret, discovery_url)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

### `GET` `/sso/{hash}/login`
**Summary**: Выполнить вход  
**Operation ID**: `49be589c97ab21fd0f4a5a8cc1d55e15`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |
| `400` | Error | `application/json`: Object  |

---

<a id="tag-sticker"></a>
## Tag: Sticker

### `POST` `/sticker`
**Summary**: Создать  
**Operation ID**: `46095995b5052344a156320f21d9111b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, private, type, format, link)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sticker/by-link/{link}`
**Summary**: Информация по link  
**Operation ID**: `368696f556c9b16c6ec4d2d4cd160558`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sticker/catalog`
**Summary**: Каталог  
**Operation ID**: `e86277575f83601554a14bdca7a95f7f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `title` | `query` | `string` | No |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sticker/installed`
**Summary**: Установленные  
**Operation ID**: `b3e5a1023456f587b5b92c3848e969be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/sticker/item/{hash}`
**Summary**: Удалить  
**Operation ID**: `96500f8ec52f29b9bcccae22e7b5ca36`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/sticker/item/{hash}`
**Summary**: Изменить  
**Operation ID**: `1af0888e4cc307eaabc10ce4586a41f9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sticker/managed`
**Summary**: Управляемые мной  
**Operation ID**: `c3089f752157a1fe0ee6a4dbcd01e473`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/sticker/{hash}`
**Summary**: Удалить  
**Operation ID**: `330b0df075004d5a4208313aec3dc377`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sticker/{hash}`
**Summary**: Информация по id  
**Operation ID**: `1025d67c7f228f87fff8c948da4951a3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Успешный ответ | `application/json`: `Ref: StickerDTO`  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/sticker/{hash}`
**Summary**: Изменить  
**Operation ID**: `b852e3f94e93eaf38ae2b5a744a6139f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, private, link)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/sticker/{hash}/install`
**Summary**: Удалить  
**Operation ID**: `c4174d8df6d78881c2e32d87d09e4d43`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/sticker/{hash}/install`
**Summary**: Установить  
**Operation ID**: `e052133bfc995a688d0f7051da707cb2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/sticker/{hash}/item`
**Summary**: Создать  
**Operation ID**: `f39cd6ff55281f12b21ca3ad6944107e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (emoji, position, file_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-storage"></a>
## Tag: Storage

### `GET` `/storage`
**Summary**: Список папок и листов  
**Operation ID**: `92d7dc0f53c5abe41898845c5040abd4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/storage/folder`
**Summary**: Создать папку  
**Operation ID**: `ffdbabe103a7f1735944722bbb6e2c96`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, position, is_private, users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/storage/folder/{folder_hash}`
**Summary**: Информация о папке  
**Operation ID**: `f8658afd04f40dfc441ecb1ee8b6e5b8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/folder/{folder_hash}/is_private`
**Summary**: Редактировать папку  
**Operation ID**: `f5b2a4476f8a371dce6207617ff89ab8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (is_private)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/storage/folder/{folder_hash}/sheet`
**Summary**: Создать лист  
**Operation ID**: `fe097afed9c3d65df2b461fa79e2827a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, position, is_private, users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/folder/{folder_hash}/title`
**Summary**: Редактировать папку  
**Operation ID**: `e8ff8d34831098ea906d204f1d029881`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/folder/{folder_hash}/user/{user_hash}/role`
**Summary**: Изменить роль пользователя в папке  
**Operation ID**: `f614a36de7a704691e1937305ac92ead`  

Произойдет изменение во всех вложенных листах

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (role)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/storage/folder/{folder_hash}/users`
**Summary**: Добавить пользователей в папку  
**Operation ID**: `4cd47a0c7da3ea978443657276c99933`  

Так же все эти пользователи будут добавлены в листы

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/item/{item_hash}/move`
**Summary**: Переместить файл  
**Operation ID**: `186d2911bbc6ac4d29324a579444d3df`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (sheet_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/item/{item_hash}/name`
**Summary**: Переименовать файл  
**Operation ID**: `d2f512818beb0f5e1d488d3d1dc4d11b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `item_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (name)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/storage/sheet/{folder_hash}/user/{user_hash}`
**Summary**: Удалить пользователя из папки  
**Operation ID**: `365928760e91aef1df6cd5002a048f09`  

Произойдет удаление во всех вложенных листах

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `folder_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/storage/sheet/{sheet_hash}`
**Summary**: Информация по листу  
**Operation ID**: `20ea1542ccba9aeab5d052ca4208c33d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/sheet/{sheet_hash}/is_private`
**Summary**: Редактировать лист  
**Operation ID**: `50918daf753e26478d66d7a2a115f2b7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (is_private)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/storage/sheet/{sheet_hash}/item`
**Summary**: Список файлов по листу  
**Operation ID**: `64f8c820816f7400607e9edb38b57665`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/sheet/{sheet_hash}/title`
**Summary**: Редактировать лист  
**Operation ID**: `10bec6569903ea3a1427b5e7b9d473cd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/storage/sheet/{sheet_hash}/user/{user_hash}`
**Operation ID**: `948569dc66cb25000a1e6c3da88a8c92`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/storage/sheet/{sheet_hash}/user/{user_hash}/role`
**Summary**: Изменить роль пользователя в листе  
**Operation ID**: `f3d206ff29558792525388e27723ec7e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (role)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/storage/sheet/{sheet_hash}/users`
**Summary**: Добавить пользователей в лист  
**Operation ID**: `93c3689c4069f20b98e0f293e7da18d5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `sheet_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-sync"></a>
## Tag: Sync

### `GET` `/sync.companyUser`
**Operation ID**: `766f581636d38dd4aaddbb3794d56082`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.contact`
**Operation ID**: `1be46b718a0dc186a9779f2e216efc79`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.message`
**Operation ID**: `23c40e2253dc0a904150e8f6dfb4098d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `subject_hash` | `query` | `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.messagePin`
**Operation ID**: `55fe9ad8ea24ccea0e5d0a6601e143fd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.profile`
**Operation ID**: `719039f5fd469a496ee6008fbb49c6d0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.project`
**Operation ID**: `611a662252e77f12f380cb2056d52cbe`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync.space`
**Operation ID**: `5a12cd8f9ecab1ea8bba5dd089d77bcf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `new` | `query` | `boolean` | No | Новый функционал |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync/project`
**Operation ID**: `0217024e59cd61049a33d365a07a42cc`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync/space`
**Operation ID**: `a148781fdbbfd11efdeffff21754572e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/sync/work`
**Operation ID**: `f2f68873067b70a3e89dfe1e9fbf4860`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-system"></a>
## Tag: System

### `GET` `/health`
**Summary**: Availability check  
**Operation ID**: `b16599f2c9f02949f8c26e4fd4ed3e67`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`:   |

### `GET` `/system/bridge/chat`
**Summary**: Получить чат  
**Operation ID**: `fa83737e57ba2a3e07fdd4c1b81c9456`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/chat`
**Summary**: Изменить чат  
**Operation ID**: `1f047bcc6bcc8185d4a0bcbfaa3fdeab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, title, users, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/chat`
**Summary**: Создать чат  
**Operation ID**: `43bc2c9eedbe29103a2d7e15cbbca53e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, title, users, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/file/server`
**Summary**: Получить URL для загрузки файла в сообщение  
**Operation ID**: `dc15a127f8b7fba5f35acaed0a1af604`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/message`
**Summary**: Получить сообщение  
**Operation ID**: `ea0bb8922acd0cfcb2bcd259e201d9ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор сообщения |
| `max_id` | `query` | `string` | No | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/message`
**Summary**: Изменить сообщение  
**Operation ID**: `9949be96e5fb23deb3ee953c0ec441a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, content)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/message`
**Summary**: Создать сообщение  
**Operation ID**: `3e1af1f6aad1185d68b70dcbe5f128ae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (id, telegram_id, max_id, chat_id, user_id, content, attachments, created_at)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/message/chat`
**Summary**: Получить список сообщений по чату  
**Operation ID**: `acf8f2ab22bac657c3a28c3c14c0ba09`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/message/read`
**Summary**: Прочитать сообщение  
**Operation ID**: `3dbec61bb2a6d6e3fc6a229911a90eff`  

Сообщения ниже от этого тоже будут прочитаны

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, user_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/user`
**Summary**: Получить пользователя  
**Operation ID**: `ea473126254142b7fb510fcda5fe779b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_id` | `query` | `string` | No | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/user`
**Summary**: Изменить пользователя  
**Operation ID**: `709a250c23b5a94e409dd25a66773ae1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, nickname, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/user`
**Summary**: Создать пользователя  
**Operation ID**: `3d1ef89c0ee5c51221741a5f84dbd6cb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, nickname, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/system/bridge/user/access`
**Summary**: Удалить доступ для пользователя  
**Operation ID**: `eeeb9ff77a9a6c2acd2652db1417f815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (account_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/user/access`
**Summary**: Создать доступ для пользователя  
**Operation ID**: `18b60a8ca7b67573e5767e3b3079e9e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, lenza_id, account_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/test`
**Operation ID**: `900615a2e55702a4098f105c5af43dbb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/system/videorooms/notify`
**Summary**: Отменить звонк  
**Operation ID**: `d63c30fb91e547ffa91bc1d093e20ac9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (key, room_hash, recipient_user_hash, payload)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/videorooms/notify`
**Summary**: Оповестить о звонке  
**Operation ID**: `10b6c7d2b0190cb8799cb11bb177df5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (key, room_hash, caller_user_hash, recipient_user_hash, payload)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/version.json`
**Summary**: Deploy version metadata  
**Operation ID**: `efcce22e4d4e4e7ee10c821514d31f92`  

Deploy metadata (channel, git sha, image tag) for ops; does not replace /version.

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/chat`
**Summary**: Изменить чат  
**Operation ID**: `1f047bcc6bcc8185d4a0bcbfaa3fdeab`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, title, users, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/chat`
**Summary**: Создать чат  
**Operation ID**: `43bc2c9eedbe29103a2d7e15cbbca53e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, title, users, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/file/server`
**Summary**: Получить URL для загрузки файла в сообщение  
**Operation ID**: `dc15a127f8b7fba5f35acaed0a1af604`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_user_id` | `query` | `string` | No | Идентификатор пользователя |
| `server` | `query` | `string` | Yes | Выбор сервера для загрузки файла |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/message`
**Summary**: Получить сообщение  
**Operation ID**: `ea0bb8922acd0cfcb2bcd259e201d9ec`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор сообщения |
| `max_id` | `query` | `string` | No | Идентификатор сообщения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/message`
**Summary**: Изменить сообщение  
**Operation ID**: `9949be96e5fb23deb3ee953c0ec441a6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, content)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/message`
**Summary**: Создать сообщение  
**Operation ID**: `3e1af1f6aad1185d68b70dcbe5f128ae`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (id, telegram_id, max_id, chat_id, user_id, content, attachments, created_at)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/message/chat`
**Summary**: Получить список сообщений по чату  
**Operation ID**: `acf8f2ab22bac657c3a28c3c14c0ba09`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор чата |
| `max_id` | `query` | `string` | No | Идентификатор чата |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/message/read`
**Summary**: Прочитать сообщение  
**Operation ID**: `3dbec61bb2a6d6e3fc6a229911a90eff`  

Сообщения ниже от этого тоже будут прочитаны

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, user_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/system/bridge/user`
**Summary**: Получить пользователя  
**Operation ID**: `ea473126254142b7fb510fcda5fe779b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `telegram_id` | `query` | `string` | No | Идентификатор пользователя |
| `max_id` | `query` | `string` | No | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PATCH` `/system/bridge/user`
**Summary**: Изменить пользователя  
**Operation ID**: `709a250c23b5a94e409dd25a66773ae1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, nickname, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/user`
**Summary**: Создать пользователя  
**Operation ID**: `3d1ef89c0ee5c51221741a5f84dbd6cb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, nickname, avatar_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/system/bridge/user/access`
**Summary**: Удалить доступ для пользователя  
**Operation ID**: `eeeb9ff77a9a6c2acd2652db1417f815`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (account_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/bridge/user/access`
**Summary**: Создать доступ для пользователя  
**Operation ID**: `18b60a8ca7b67573e5767e3b3079e9e9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (telegram_id, max_id, lenza_id, account_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-system-videorooms"></a>
## Tag: System_Videorooms

### `DELETE` `/system/videorooms/notify`
**Summary**: Отменить звонк  
**Operation ID**: `d63c30fb91e547ffa91bc1d093e20ac9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (key, room_hash, recipient_user_hash, payload)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/system/videorooms/notify`
**Summary**: Оповестить о звонке  
**Operation ID**: `10b6c7d2b0190cb8799cb11bb177df5a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (key, room_hash, caller_user_hash, recipient_user_hash, payload)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-team"></a>
## Tag: Team

### `GET` `/team`
**Operation ID**: `7c110906ee02cbad5183524d8792731b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `order` | `query` | `string` | No |  |
| `sort` | `query` | `string` | No |  |
| `s` | `query` | `string` | No | Строка поиска |
| `date` | `query` | `integer` | No | Выборка записей у которых было изменение с данного времени |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team`
**Operation ID**: `d1d81828d55fb52040bb770388683078`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, mention, show_separate, allow_mention, color, private)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/chat/{chat_hash}`
**Operation ID**: `49c3fc31990e49612ecbe2c84ea3cf55`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `chat_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/check/mention`
**Operation ID**: `281760611cee439b83c5baa63773ed40`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | No | Для исключения текущей группы |
| `mention` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/user/allow_invite`
**Operation ID**: `b3e7d3e46533ac895b3c489cf3225f48`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `s` | `query` | `string` | No | Поиск |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 30 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}`
**Operation ID**: `08cc0d5f223d72bbf81dcda1e6cd4c64`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/{hash}`
**Operation ID**: `09604d2dab527fb41045623ce74b97f9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/team/{hash}`
**Operation ID**: `1263f040c0f241cabbbbc9a574eeaf43`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (title, description, mention, show_separate, allow_mention, color, private)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/{hash}/access`
**Operation ID**: `ad726a792678d195c0969266fc9fe403`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}/access/{user_hash}`
**Operation ID**: `135e5bb53d74794fa801a975036073ea`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team/{hash}/access/{user_hash}`
**Operation ID**: `a5dfdec44246e048497742dc98cb6f14`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}/chat`
**Operation ID**: `4d5c3a4570013d5f96a5bb68d8a1e75b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (subjects)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/{hash}/chat`
**Operation ID**: `205b54d6e0b445f13771b9a1cfdd385c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team/{hash}/chat`
**Operation ID**: `4eeeeeeba4e7600e7c657c2e95a4a73e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (subjects)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}/chat/{chat_hash}`
**Operation ID**: `a237b4175935d489abb2def39f49ca63`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team/{hash}/chat/{chat_hash}`
**Operation ID**: `eaaf8f9ba4de267c43d96cc9f6495d8c`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `chat_hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}/user`
**Operation ID**: `ec85024822360aa6fb3b1efa8d9a3f3f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/team/{hash}/user`
**Operation ID**: `6b5053c901ed7036bb418b280cb65c24`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `s` | `query` | `string` | No | Строка поиска |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team/{hash}/user`
**Operation ID**: `83ce73bf89595b2daf29a416d8a6f6d0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (users)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/team/{hash}/user/{user_hash}`
**Operation ID**: `8ebd352f3c4b270280e875d1928728d4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes | хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/team/{hash}/user/{user_hash}`
**Operation ID**: `9ff4d73ef3f127bae24b1f43934b6502`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `user_hash` | `path` | `string` | Yes | хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-thread"></a>
## Tag: Thread

### `GET` `/chat/thread/count`
**Summary**: Кол-во тредов  
**Operation ID**: `88d4a3fd6ad0a13e52b7256006e092ed`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `show` | `query` | Object | No | Отображение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/chat/{hash}/watcher`
**Summary**: Удаление наблюдателя|ей  
**Operation ID**: `97cd5b25f7b311024f31c7fdfc5b9f7b`  

Удаляет пользователя или пользователей из списка наблюдателей если они там есть

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/chat/{hash}/watcher`
**Summary**: Список наблюдателей  
**Operation ID**: `d62415e6d1d55e1c60a09ac0ff62737d`  

Список наблюдателей тредса

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/chat/{hash}/watcher`
**Summary**: Добавление наблюдателя|ей  
**Operation ID**: `d325abe77d7958e3808f7f1927a7827b`  

Добавляет пользователя или пользователей в список наблюдателей если их там нету

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор тредса |
| `user_hash` | `query` | Array of `string` | No | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/message`
**Summary**: Создать сообщение  
**Operation ID**: `e8c216ac24c5d47ea1a844707c95df1f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (id, tmp_key, message_tmp_key , content, links[], subject_hash, send_to_chat, send_to_chat_hash , voice_id, voice, waveform, attachments, tags, bridge_id)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-user"></a>
## Tag: User

### `GET` `/user`
**Summary**: Список контактов  
**Operation ID**: `1c2a32b370a43ffe42370a43a76a3602`  

Для обычного пользователя возвращает всех по статусу ACTIVE, INVITED
        Для гостя возвращает только FRIEND
        Если в компании настройка view_contact_book_company, то возвращает только FRIEND

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user.createChat`
**Summary**: Создает или возвращает идентификатор приватного чата  
**Operation ID**: `ae0c7f660dca6d8438f88bb5023a912d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Идентификатор пользователя |
| `hash` | `query` | `string` | No | Идентификатор пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user/add`
**Summary**: Добавить пользователя(ей) в контактную книгу  
**Operation ID**: `5aba3d8deba5380ff07644641a7c1cd5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `ids` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `message` | `query` | `string` | No | Приветственное сообщение |
| `tmp_key` | `query` | `string` | No | Рандомный ключ. Не является идентификатором |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/birthday`
**Summary**: List user birthday  
**Operation ID**: `26e17e40a86c766c4d96965ddfbc3d93`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/by-login/{login}`
**Summary**: Профиль пользователя по логину  
**Operation ID**: `c826725fc83ff46721fcb4ac2373e7c2`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `login` | `path` | `string` | Yes | Логин пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/count`
**Summary**: Кол-во контактов в вашей книге  
**Operation ID**: `f6d7a4cf50aaf2d664dde417e3b3255d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/emoji`
**Operation ID**: `a9fac6a9238d83a589e720e6c6d4b375`  

Список статусов друзей

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `date` | `query` | `integer` | No | Метка UTC секунды |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user/invite`
**Summary**: Создать приглашение в компанию  
**Operation ID**: `8a983c9484e568bb6a5480b716fed6ee`  

Только если стоит подтверждение: Администратору придет сообщение с type=INVITED_REQUEST (Параметры для перевода в поле param:[]) и кнопками подтверждения или отмены.<br> 
Пользователю после действий администратора придет сообщение с type=INVITED_REQUEST_ACCEPTED или type=INVITED_REQUEST_REJECTED (Параметры для перевода в поле param:[]).<br> 
Исходные сообщении у администраторов будут отредактированные с заменой кнопок действия.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (company_id, email, reason, expired_at, status, subject, message, team)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/online/last`
**Summary**: Дата последнего онлайна  
**Operation ID**: `c5dd840889cad111c8d85eff4bf44b98`  

При передаче нескольких пользователей в ответ придет массив

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | Array of `string` | No | Идентификаторы пользователей, если нету вернет всю контактную книгу |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}`
**Summary**: Профиль пользователя  
**Operation ID**: `eab8446f6592eb43e8d65acc0c571e22`  

Для получения display_nickname и ролей сервера нужно передать параметр arena_id

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `arena_id` | `query` | `string` | No | Идентификатор сервера arena |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user/{hash}`
**Summary**: Добавить пользователя в контактную книгу  
**Operation ID**: `1c155e064a23fc0a0e02a2285998b348`  

Только для Арены

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/user/{hash}/accept`
**Summary**: Принять заявку  
**Operation ID**: `aa3f0af2e804ac5223555fdfb84f2ee5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}/arena/together`
**Summary**: Общие сервера в которых состоит пользователь  
**Operation ID**: `585f68dcb745737dfaaee09c5e2595fd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}/avatar`
**Summary**: Список всех аватарок пользователя  
**Operation ID**: `50c82208708fd27ff015567d89c9d72f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/user/{hash}/block`
**Summary**: Разблокировать пользователя  
**Operation ID**: `4ee6b3f82de785f24bb16025b86380af`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user/{hash}/block`
**Summary**: Заблокировать пользователя только у себя  
**Operation ID**: `1340d7e5ddf17bb9147ab3a254f7783b`  

Если нету записи в друзьях, то создаст её только с 1 стороны. от запросившего к пользователю

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}/chat/owner_or_admin`
**Summary**: Список чатов(всех типов) где пользователь admin || owner  
**Operation ID**: `73bc79e1e0c1c16cd9a3332a7c04ae12`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}/chat/together`
**Summary**: Общие чаты в которых состоишь ты и пользователь  
**Operation ID**: `9889d164635ed5669b3c1a38dc23a4a0`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/user/{hash}/reject`
**Summary**: Отклонить заявку  
**Operation ID**: `911bbe2d06e5c4916fd1f78e8d97a2a1`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Хэш пользователя |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/user/{hash}/share`
**Summary**: Шаринг контакта в чат  
**Operation ID**: `a2ac0777dc5c87c0de8531f3b1f41e61`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes | Идентификатор пользователя |
| `subject_hash` | `query` | Array of `string` | No | Идентификатор чата |
| `content` | `query` | `string` | No | Сообщение |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/user/{hash}/status`
**Summary**: Получить статус пользователя  
**Operation ID**: `5e6b13ea424fae56b925d09ca8608d60`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-voice"></a>
## Tag: Voice

### `POST` `/voice/push`
**Summary**: Создать оповещение на телефон  
**Operation ID**: `217148a0b09f41e4609b520e80c678b8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Request Body
- Content-Type: `multipart/form-data`
  Schema: Object (who_hash, hash, user_hash)

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-work"></a>
## Tag: Work

### `DELETE` `/work.delProject`
**Operation ID**: `9130780d1c37cf7b564ba7b72b8c9c8a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work.delSpace`
**Operation ID**: `6ec8055c6f3bc6664ddb8105f824e878`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work.delStatus`
**Operation ID**: `849c7810fb53fd9addd897ef894b417f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | No | Идентификатор |
| `ids` | `query` | Array of `integer` | No | Идентификаторы |
| `status_id` | `query` | `integer` | No | В какой статус перенести работы если они есть |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work.delWork`
**Operation ID**: `c58b2eb97900086210ef010b3bd6d7f8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work.getList`
**Summary**: List all Space + Project  
**Operation ID**: `d8440ca67d233c11361e9f2d3915b3b6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `archive` | `query` | `boolean` | No | Только архивные проекты |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`:   |
| `400` | Invalid Parameter |  |
| `401` | Unauthorized |  |
| `404` | No Function |  |
| `500` | Internal Server Error |  |

### `PUT` `/work.setOrder`
**Summary**: Изменить порядок работы  
**Operation ID**: `0d4726afbacc11cb1250df13fc086d99`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `work_id` | `query` | `integer` | Yes | Идентификатор |
| `tab_id` | `query` | `string` | No | Наименование |
| `order` | `query` | `number` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work.setOrderTab`
**Summary**: Изменить порядок таба  
**Operation ID**: `2bc639d694ccbd0cba57fe0d8f3fdc93`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `query` | `string` | Yes | Идентификатор |
| `order` | `query` | `number` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event`
**Summary**: Список всех событий  
**Operation ID**: `6fb710fa6a550a1e96f0f63d3933abc8`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/count`
**Summary**: Каунтер событий по группе  
**Operation ID**: `5da6cceb67f37a76b73bcfcb7f09c48f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/delete`
**Summary**: Поставить метку удалено для всего  
**Operation ID**: `187b6f77a3464505be0f70ae4acf7d74`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/work/{id}`
**Summary**: Последнее событие по работе  
**Operation ID**: `dcc855cd7d8adf37e149a6bf81ff88a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `ea3b3c72073cf80ff5a7f71b5d7a92b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `065d3c3432b962187970a47cc122161f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/work/{id}/list`
**Summary**: Список истории действий  
**Operation ID**: `a00f8f2ed51483546068a343925f8baf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/read`
**Summary**: Снять метку прочитано  
**Operation ID**: `4765e30bfd5d9711b4dfa1d3464b69e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/read`
**Summary**: Поставить метку прочитано  
**Operation ID**: `a3c22502df39f8ccb767031edc24d4a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/snooze`
**Summary**: Снять метку отложено  
**Operation ID**: `6ad4ecbd53e0b49a08b032693f69deeb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/snooze`
**Summary**: Поставить метку отложено  
**Operation ID**: `2e7fee68dc467f8de5aefefaa957c226`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `value` | `query` | `integer` | No | timestamp |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/setting`
**Summary**: Список настроек  
**Operation ID**: `611d7514032bae2de91e850189e7f3b3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/setting/subscription`
**Summary**: Удалить подписку  
**Operation ID**: `be56d39cd90b678db39e31e7727d55be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/event/setting/subscription`
**Summary**: Добавить подписку  
**Operation ID**: `27342a7ef5ee3988ea8dce54a595302a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/item/deadline`
**Summary**: Заменить срок выполнения  
**Operation ID**: `09c626abf6c05c52edfee93225e1e156`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `deadline` | `query` | `number` | Yes | Срок выполнения |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/item/delete`
**Summary**: Массовое удаление  
**Operation ID**: `c083cd306152f715d421634514ea9d3a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/item/executor`
**Summary**: Удалить исполнителей  
**Operation ID**: `7f3ee43358d5c34f715f46e4a8a0186f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/item/executor`
**Summary**: Добавить исполнителей  
**Operation ID**: `4b86b45d23c9ff727ef4968b7bfcf568`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/item/follower`
**Summary**: Удалить фолловеров  
**Operation ID**: `f046ca3056d32c1a22cf804585b83b91`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/item/follower`
**Summary**: Добавить фолловеров  
**Operation ID**: `e7492037d04f1078f779a9875f8395a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `users` | `query` | Array of `string` | Yes | Идентификаторы пользователей |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/item/priority`
**Summary**: Заменить срок выполнения  
**Operation ID**: `f6dbd1eac6f40a7c96e9a4d9d43836de`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `priority` | `query` | `number` | Yes | Приоритет |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/item/restore`
**Summary**: Массовое восстановление удаленных  
**Operation ID**: `07c5872451992f4169a1e6dd91d13d86`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/item/status`
**Summary**: Заменить статусы  
**Operation ID**: `bcc4580e4356b697863b869592393a6d`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `status` | `query` | `number` | Yes | Статус работ |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/item/tag`
**Summary**: Удалить теги  
**Operation ID**: `6d66637e5e09fae66982ae38e4925422`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `tags` | `query` | Array of `integer` | Yes | Список тегов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/item/tag`
**Summary**: Добавить теги  
**Operation ID**: `449d45a11e06902e633944317d5f0088`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `works` | `query` | Array of `integer` | Yes | Идентификаторы работ |
| `tags` | `query` | Array of `integer` | Yes | Список тегов |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/list`
**Summary**: Список спейсов и их проектов  
**Operation ID**: `40714d57b6c070152562a3ebd5be7cb6`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `archive` | `query` | `boolean` | No | Только архивные проекты(по умолчанию активные) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/order/subtask`
**Summary**: Изменить порядок подработы  
**Operation ID**: `ca258187720cff956d0683d78f4270d9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `work_id` | `query` | `integer` | Yes | Идентификатор |
| `order` | `query` | `number` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/project/{id}`
**Summary**: Информация о проекте  
**Operation ID**: `f2ff6fa3916dfcfe913e3111b244a856`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/project/{id}/avatar`
**Summary**: Удаление аватарки проекта  
**Operation ID**: `1acdd51fbe65429a2900dbcfaa043aef`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/project/{id}/export`
**Summary**: Выгрузить все работы в файл  
**Operation ID**: `d1035e3feebd536f93be7fb5f6e37378`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/project/{id}/order`
**Summary**: Изменить порядок сортировки project  
**Operation ID**: `eff177792514a13005555e222a5f6e8d`  

У каждого пользователя своя

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор проекта |
| `order` | `query` | `number` | Yes | Порядковый номер |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/space/{id}`
**Summary**: Информация о спейсе  
**Operation ID**: `f5d71b18a23b1a7bb3dcdd24645d1a1b`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор спейсы |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/space/{id}/order`
**Summary**: Изменить порядок сортировки space  
**Operation ID**: `7a85246410834db96e4c505d5d937f47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор спейса |
| `order` | `query` | `number` | Yes | Порядковый номер |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/status`
**Summary**: Добавление статусов  
**Operation ID**: `2dab5344c6bbb69136dfe3de3bd7c4be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | No | Идентификатор проекта |
| `space_id` | `query` | `integer` | No | Идентификатор спейса |
| `status` | `query` | `string` | Yes | Список статусов (Возможные значения status: draft,active,done,closed. Возможные значения color из базы цветов) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/status`
**Summary**: Редактирование статусов  
**Operation ID**: `f82aa0ef82d467b1debe27d1bcbaaf4e`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `status` | `query` | `string` | Yes | Список статусов (Возможные значения status: draft,active,done,closed. Возможные значения color из базы цветов) |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/tab`
**Summary**: Список табов  
**Operation ID**: `05fd1363e53a4bc43f9c5aade7aeea76`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `space_id` | `query` | `integer` | No |  |
| `project_id` | `query` | `integer` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/work/link`
**Summary**: Информация о работе по линку  
**Operation ID**: `03f53e34fc325025680cf66751e1da61`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `link` | `query` | `string` | Yes | Идентификатор работы |
| `tab_id` | `query` | `string` | No | Идентификатор таба |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/work/{id}`
**Summary**: Информация о работе  
**Operation ID**: `270ffe1d30e4dd9e9bf515896ecaaecd`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes | Идентификатор работы |
| `tab_id` | `query` | `string` | No | Идентификатор таба |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/{id}/file/{hash}`
**Summary**: Удалить файл у работы  
**Operation ID**: `aa9df130e701283241dfe8ba5ffef801`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/{id}/file/{hash}`
**Summary**: Добавить файл к работе  
**Operation ID**: `7f597cd68f723670c821df1e3d644a47`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `integer` | Yes |  |
| `hash` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

<a id="tag-worktest"></a>
## Tag: WorkTest

### `POST` `/workTest.create`
**Summary**: Создать публичную|приватную ссылку на проект (Может вызвать администратор проекта)  
**Operation ID**: `8678535dad885b7625510ddbe62f5d9d`  

**Публичная ссылка:**<br>
Позволяет создать 1 ссылку без указания доп параметров(содержит только дату действия и описание).<br>
По данной ссылке может пройти любой пользователь и выполнить регистрацию для получения приватной ссылки на прохождение теста.
<br><br>
**Приватная ссылка:**<br>
Позволяет создать 1 именную(приватную) ссылку которая привязана к конкретному пользователю(Содержит дату действия, описание, фио и остальные данные).<br>
По данной ссылке должен проходить только ток кто будет проходить данный тест.

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes | Идентификатор проекта |
| `is_public` | `query` | `boolean` | No | При true кандидат должен будет выполнить регистрацию соответствующим методом |
| `name` | `query` | `string` | No | Имя<br>Только при `is_public=false`, обязательный |
| `surname` | `query` | `string` | No | Фамилия<br>Только при `is_public=false`, обязательный |
| `email` | `query` | `string` | No | Почта<br>Только при `is_public=false` (Можно не указывать) |
| `send_email` | `query` | `boolean` | No | Отправить приглашение на E-mail<br>Только при `is_public=false` и наличии `email` |
| `phone` | `query` | `string` | No | Телефон<br>Только при `is_public=false` (Можно не указывать) |
| `send_sms` | `query` | `boolean` | No | Отправить приглашение по SMS<br>Только при наличии `is_public=false` , `email` и `phone` |
| `description` | `query` | `string` | No | Описания для клиента при переходе по ссылке |
| `files` | `query` | Array of `integer` | No | Файлы<br>Только при `is_public=false` |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/workTest.get`
**Summary**: Список hash ссылок  
**Operation ID**: `a3cd0c8e48e2a7b7b15634eca47573a5`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes |  |
| `offset` | `query` | `integer` | No |  |
| `limit` | `query` | `integer` | No | Max 100 |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/workTest.getStage`
**Summary**: Просмотр стадий ответа бота  
**Operation ID**: `628abf9065eb788944429929d5050caf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `project_id` | `query` | `integer` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/workTest.registration`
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
| `responsible_id` | `query` | `integer` | No | Костыль для фронта. Ответственный за выполнения тестирования. (По умолчанию создатель теста) |
| `attachments` | `query` | Array of `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/workTest.uploadUrl`
**Summary**: Получение уникального URL для загрузки файла  
**Operation ID**: `50590bb62c99051238e0cd77b1d0d913`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` | Success | `application/json`: Object (response)  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/workTest.workAddMessage`
**Summary**: Добавление комментария  
**Operation ID**: `ed2386b2426f4c54c16a0d46b20dcdd4`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `hash` | `query` | `integer` | Yes | hash из ссылки |
| `content` | `query` | `string` | Yes |  |
| `attachments` | `query` | Array of `string` | No |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/count`
**Summary**: Каунтер событий по группе  
**Operation ID**: `5da6cceb67f37a76b73bcfcb7f09c48f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/delete`
**Summary**: Поставить метку удалено для всего  
**Operation ID**: `187b6f77a3464505be0f70ae4acf7d74`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/work/{id}`
**Summary**: Последнее событие по работе  
**Operation ID**: `dcc855cd7d8adf37e149a6bf81ff88a7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `ea3b3c72073cf80ff5a7f71b5d7a92b9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/delete`
**Summary**: Поставить метку удалено  
**Operation ID**: `065d3c3432b962187970a47cc122161f`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/group/work/{id}/list`
**Summary**: Список истории действий  
**Operation ID**: `a00f8f2ed51483546068a343925f8baf`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/read`
**Summary**: Снять метку прочитано  
**Operation ID**: `4765e30bfd5d9711b4dfa1d3464b69e7`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/read`
**Summary**: Поставить метку прочитано  
**Operation ID**: `a3c22502df39f8ccb767031edc24d4a9`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/group/work/{id}/snooze`
**Summary**: Снять метку отложено  
**Operation ID**: `6ad4ecbd53e0b49a08b032693f69deeb`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `POST` `/work/event/group/work/{id}/snooze`
**Summary**: Поставить метку отложено  
**Operation ID**: `2e7fee68dc467f8de5aefefaa957c226`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `id` | `path` | `string` | Yes |  |
| `value` | `query` | `integer` | No | timestamp |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `GET` `/work/event/setting`
**Summary**: Список настроек  
**Operation ID**: `611d7514032bae2de91e850189e7f3b3`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `DELETE` `/work/event/setting/subscription`
**Summary**: Удалить подписку  
**Operation ID**: `be56d39cd90b678db39e31e7727d55be`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

### `PUT` `/work/event/setting/subscription`
**Summary**: Добавить подписку  
**Operation ID**: `27342a7ef5ee3988ea8dce54a595302a`  

#### Parameters
| Name | In | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `type` | `query` | `Ref: Types-Work-Event-Type` | Yes | Тип |
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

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
| `` | `` | string | No |  |

#### Responses
| Code | Description | Schema |
| --- | --- | --- |
| `200` |  |  |
| `400` |  |  |
| `401` |  |  |
| `404` |  |  |
| `500` |  |  |

---

## Data Schemas / Models

### `Arena-Avatar`
Type: `object`  
### `Arena-Section`
Type: `object`  
### `Arena-Settings`
Type: `object`  
Структура настроек Arena-сервера  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `message_content_moderation` | `Ref: Types-Company-Settings-MessageContentModeration` | No |  |
| `message_toxicity_moderation` | `Ref: Types-Company-Settings-MessageToxicityModeration` | No |  |
| `message_moderation_custom_words` | Array of `string` | No | Кастомный словарь стоп-слов сервера |
| `version` | `integer` | No |  |

### `Assistant-User-Invite-Status`
Type: `string`  
Статус пользователя при приглашении  
### `Background`
Type: `object`  
### `Bookmark-Parse-View`
Type: `object`  
Структура закладок парсинг  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | `string` | No | Заголовок |
| `description` | `string` | No | Описание |
| `url` | `string` | No | Url |
| `icon` | `string` | No | Описание |

### `Bookmark-View`
Type: `object`  
Структура закладок  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No | Идентификатор |
| `created_at` | `integer` | No | Дата создания |
| `title` | `string` | No | Заголовок |
| `url` | `string` | No | Url |
| `sort` | `number` | No | Сортировка |
| `icon` | `string` | No | Url |
| `folder_id` | `string` | No | Идентификатор папки |

### `Chat-Avatar`
Type: `object`  
### `Chat-Settings`
Type: `object`  
Структура настроек чата  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `view_history` | `boolean` | No | Видеть полную историю чата |
| `user_add_user` | `boolean` | No | Возможность добавлять участников из своей рабочей области |
| `user_add_other_user` | `boolean` | No | Возможность добавлять участников из чужой рабочей области |
| `message_copy_forward_download` | `boolean` | No | Копировать, сохранять и пересылать данные |
| `create_call` | `boolean` | No | Возможность совершить звонок |
| `edit_message` | `boolean` | No | Редактировать отправленные сообщения |
| `write_message` | `boolean` | No | Могут писать в этом чате (ВСЕ участники включая админов) |
| `write_message_who` | `Ref: Types-Chat-Settings-WriteMessageWho` | No |  |
| `write_message_thread` | `boolean` | No | Могут писать комментарии в этом чате (ВСЕ участники включая админов) |
| `write_message_thread_who` | `Ref: Types-Chat-Settings-WriteMessageThreadWho` | No |  |
| `alpha_message` | `boolean` | No | Возможность использовать альфу в сообщениях |
| `add_reaction` | `boolean` | No | Возможность проставлять реакции на сообщения |
| `who_write_message_in_channel` | `Ref: Types-Chat-Settings-WhoWriteMessageInChannel` | No |  |
| `who_can_archive_channel` | `Ref: Types-Chat-Settings-WhoCanArchiveChannel` | No |  |
| `who_can_archive_group` | `Ref: Types-Chat-Settings-WhoCanArchiveGroup` | No |  |
| `message_content_moderation` | `Ref: Types-Chat-Settings-MessageContentModeration` | No |  |
| `message_toxicity_moderation` | `Ref: Types-Chat-Settings-MessageToxicityModeration` | No |  |
| `change_sender` | `boolean` | No |  |
| `enable_logs` | `boolean` | No |  |
| `hidden_default` | `boolean` | No |  |
| `is_company` | `boolean` | No |  |
| `require_tag` | `boolean` | No | Требовать указывать тег при создании сообщения |
| `slow_mode` | `Ref: Types-Chat-Settings-SlowMode` | No |  |

### `Chat-Tag`
Type: `object`  
Тег сообщения (справочник тегов канала)  
### `Chat-View-Activity`
Type: `object`  
Структура активити  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No |  |
| `type` | Object | No |  |
| `date` | `integer` | No |  |
| `unread` | `boolean` | No |  |
| `message` | Object | No |  |
| `thread` | Object | No |  |

### `Chat-View-Activity-Message`
Type: `object`  
Структура сообщения в активити  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `hash` | `string` | No |  |
| `subject_hash` | `string` | No |  |
| `user_hash` | `string` | No |  |
| `message` | `string` | No |  |
| `kind` | Array of `Ref: Types-Chat-View-MessageKind` | No |  |
| `created_at_ms` | `integer` | No |  |
| `status` | Object | No |  |
| `reaction` | Array of  | No |  |
| `type` | Object | No |  |
| `translate_key` | `string` | No |  |
| `param` | Array of Object (custom) | No |  |
| `system_json` | Array of Object (custom) | No |  |
| `tmp_key` | `string` | No |  |

### `Chat-View-Activity-Thread`
Type: `object`  
Структура треда в активити  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `source` | Object | No |  |

### `Chat-View-All`
Type: `object`  
Обычная структура списка чатов  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No | Идентификатор чата |
| `title` | `string` | No | Наименование чата |
| `type` | Object | No | Тип чата |
| `section_id` | `string` | No | Секция в которой лежит чат |
| `updated_at` | `integer` | No | Дата обновления |
| `avatar` | `string` | No | Ссылка на аватарку |
| `reactions` | `boolean` | No | Есть реакция на сообщение |
| `count_unread` | `integer` | No | Кол-во новых сообщений |
| `count_unread_alpha` | `integer` | No | Кол-во новых сообщений с альфой |
| `count_unread_thread` | `integer` | No | Кол-во новых сообщений в тредах этого чата |
| `archived_at` | `integer` | No | Дата архивирования |
| `count_user` | `integer` | No | Кол-во участников чата |
| `draft` | `boolean` | No | Есть черновик в инпуте |
| `hidden_at` | `integer` | No | Дата скрытия чата |
| `last_read_at_ms` | `integer` | No | Дата последний прочитки |
| `is_member` | `boolean` | No | Участник чата |
| `notification` | `Ref: Chat-View-Notification` | No |  |
| `last_message_at` | `integer` | No |  |

### `Chat-View-Direct`
Type: `object`  
Директ структура списка чатов  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `message` | Object | No |  |
| `last_reaction` | Array of  | No |  |
| `last_message_at` | `integer` | No |  |

### `Chat-View-Info-Chat`
Type: `object`  
Полная структура чата  
### `Chat-View-Info-ChatStatic`
Type: `object`  
Статичная информация о чате + settings (кэшируемая)  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `source` | Object | No |  |
| `notification` | Array of  | No |  |
| `bookmarks` | Array of `Ref: Bookmark-View` | No | array> Закладки чата |

### `Chat-View-Info-Thread`
Type: `object`  
Полная структура треда  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `type` | Object | No |  |
| `created_at` | `integer` | No |  |
| `updated_at` | `integer` | No |  |
| `created_by` | `string` | No |  |
| `is_draft` | `boolean` | No |  |
| `users` | Array of Object (custom) | No |  |
| `participants` | Array of Object (custom) | No |  |
| `count_users` | `integer` | No |  |
| `count_unread` | `integer` | No |  |
| `count_unread_alpha` | `integer` | No |  |
| `message_id_first` | Array of Object (custom) | No |  |
| `message_tmp_key_first_unread` | `string` | No |  |
| `message_id_first_unread` | `integer` | No |  |
| `message_id_last` | Object | No |  |
| `messages` | Array of Object (custom) | No |  |
| `last_read_at_ms` | `integer` | No |  |
| `reactions` | Array of Object (custom) | No |  |
| `settings` |  | No |  |
| `last_message_at` | `integer` | No |  |
| `source` | Object | No |  |
| `count_replies` | `integer` | No |  |
| `message_parent` | Array of Object (custom) | No |  |
| `notification` | Array of Object (custom) | No |  |

### `Chat-View-Message`
Type: `object`  
Структура сообщения в чате  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `hash` | `string` | No |  |
| `user_hash` | `string` | No |  |
| `message` | `string` | No |  |
| `kind` | Array of `Ref: Types-Chat-View-MessageKind` | No |  |
| `created_at_ms` | `integer` | No |  |
| `status` | Object | No |  |
| `type` | Object | No |  |
| `translate_key` | `string` | No |  |
| `param` | Array of Object (custom) | No |  |
| `system_json` | Array of Object (custom) | No |  |
| `tmp_key` | `string` | No |  |
| `work` | Object | No |  |
| `contact` | Object | No |  |
| `is_cancel` | `boolean` | No | Сообщение удалено (в превью попадает, только если у него остался тред) |

### `Chat-View-Minimal`
Type: `object`  
Структура чатов минимальная. Для общего списка  
### `Chat-View-Notification`
Type: `object`  
Структура настроек оповещения  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | `Ref: Types-Chat-Notification-Type` | No |  |
| `sound` | `Ref: Types-Chat-Notification-Sound` | No |  |

### `Chat-View-Popular`
Type: `object`  
Структура популярных чатов  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `sort` | `integer` | No |  |

### `Chat-View-Reaction`
Type: `object`  
Структура реакции в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | `string` | No |  |
| `user` | Array of `string` | No |  |
| `count` | `integer` | No |  |
| `message_id` | `integer` | No |  |
| `created_at` | `integer` | No |  |

### `Chat-View-Standard`
Type: `object`  
Структура чата базовая  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `title` | `string` | No |  |
| `translate_key` | `string` | No |  |
| `description` | `string` | No |  |
| `avatar` | `string` | No |  |
| `type` | Object | No |  |
| `created_at` | `integer` | No |  |
| `created_by` | `string` | No |  |
| `sorting` | `integer` | No |  |
| `is_archive` | `boolean` | No |  |
| `hidden_at` | `integer` | No |  |
| `notification` | Array of Object (custom) | No |  |
| `draft` | Array of Object (custom) | No |  |
| `app` | Array of Object (custom) | No |  |
| `users` | Array of Object (custom) | No |  |
| `departments` | Array of Object (custom) | No |  |
| `count_pin` | `integer` | No |  |
| `count_unread` | `integer` | No |  |
| `count_unread_alpha` | `integer` | No |  |
| `count_unread_thread` | `integer` | No |  |
| `message_id_first` | Array of Object (custom) | No |  |
| `message_tmp_key_first_unread` | `string` | No |  |
| `message_id_first_unread` | `integer` | No |  |
| `message_id_last` | Object | No |  |
| `messages` | Array of Object (custom) | No |  |
| `last_read_at_ms` | `integer` | No |  |
| `archived_at` | `integer` | No |  |
| `section` | Array of Object (custom) | No |  |
| `reactions` | Array of Object (custom) | No |  |
| `options` | Array of Object (custom) | No |  |
| `settings` |  | No |  |
| `last_message_at` | `integer` | No |  |
| `bookmarks` | Array of Object (custom) | No |  |
| `folders` | Array of Object (custom) | No |  |

### `Company-Avatar`
Type: `object`  
### `Company-Section`
Type: `object`  
### `Company-Settings`
Type: `object`  
Структура настроек компании  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `who_can_create_channel` | `Ref: Types-Company-Settings-WhoCanCreateChannel` | No |  |
| `who_can_create_voice_channel` | `Ref: Types-Company-Settings-WhoCanCreateVoiceChannel` | No |  |
| `who_can_create_group` | `Ref: Types-Company-Settings-WhoCanCreateGroup` | No |  |
| `who_can_create_voice_group` | `Ref: Types-Company-Settings-WhoCanCreateVoiceGroup` | No |  |
| `who_can_invite_user` | `Ref: Types-Company-Settings-WhoCanInviteUser` | No |  |
| `available_users_in_global_search` | `Ref: Types-Company-Settings-AvailableUsersInGlobalSearch` | No |  |
| `notification_new_user_in_company` | `Ref: Types-Company-Settings-NotificationNewUserInCompany` | No |  |
| `view_contact_book_company` | `Ref: Types-Company-Settings-ViewContactBookCompany` | No |  |
| `view_contact_book_organization` | `Ref: Types-Company-Settings-ViewContactBookOrganization` | No |  |
| `enable_integration` | `Ref: Types-Company-Settings-EnableIntegration` | No |  |
| `who_write_message_in_channel` | `Ref: Types-Company-Settings-WhoWriteMessageInChannel` | No |  |
| `who_can_archive_channel` | `Ref: Types-Company-Settings-WhoCanArchiveChannel` | No |  |
| `who_can_archive_group` | `Ref: Types-Company-Settings-WhoCanArchiveGroup` | No |  |
| `who_can_add_users_in_group_or_channel` | `Ref: Types-Company-Settings-WhoCanAddUsersInGroupOrChannel` | No |  |
| `who_can_call_in_channel` | `Ref: Types-Company-Settings-WhoCanCallInChannel` | No |  |
| `who_can_call_in_group` | `Ref: Types-Company-Settings-WhoCanCallInGroup` | No |  |
| `who_can_create_team` | `Ref: Types-Company-Settings-WhoCanCreateTeam` | No |  |
| `message_content_moderation` | `Ref: Types-Company-Settings-MessageContentModeration` | No |  |
| `message_toxicity_moderation` | `Ref: Types-Company-Settings-MessageToxicityModeration` | No |  |
| `message_moderation_apply_to_dm` | `boolean` | No | Применять модерацию к личным сообщениям (DM) |
| `message_moderation_custom_words` | Array of `string` | No | Кастомный словарь стоп-слов рабочей области |
| `company_section` | `boolean` | No |  |
| `shared_cross_visibility` | `boolean` | No |  |
| `version` | `integer` | No |  |
| `updated_at` | `integer` | No |  |

### `Folder-View`
Type: `object`  
Структура папки  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No | Идентификатор |
| `created_at` | `integer` | No | Дата создания |
| `title` | `string` | No | Заголовок |
| `sort` | `number` | No | Сортировка |
| `is_empty` | `boolean` | No | Пустая папка |

### `GifItemDTO`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | `string` | No |  |
| `url` | `string` | No |  |
| `url_150` | `string` | No |  |
| `media_formats` | Array of  | No |  |

### `Integration`
Type: `object`  
### `Integration-RSS-Channel`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | `string` | No |  |
| `link` | `string` | No |  |
| `description` | `string` | No |  |

### `Link-View`
Type: `object`  
Структура линка  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No | Идентификатор линка |
| `created_at` | `integer` | No | Дата создания |
| `thumb_url` | `string` | No | Ссылка превью |
| `thumb_width` | `integer` | No | Ширина превью |
| `thumb_height` | `integer` | No | Высота превью |
| `service_type` | Object | No | Тип сервиса. (Индивидуальный параметр под определенный сайт, от него зависит поле additional) |
| `service_icon` | `string` | No | Ссылка на иконку сервиса |
| `service_url` | `string` | No | Ссылка на главную страницу сервиса |
| `service_name` | `string` | No | Наименование сервиса |
| `url` | `string` | No | Оригинальная ссылка в сообщении |
| `title` | `string` | No | Заголовок ссылки |
| `name` | `string` | No | Наименование |
| `text` | `string` | No | Краткое описание ссылки |
| `additional` | Array of Object | No | Дополнительные параметры в зависимости от service_type |
| `user` | Object | No | Информация о создателе |
| `sort` | `number` | No | Сортировка |
| `folder_id` | `string` | No | Идентификатор папки |
| `subject_hash` | `string` | No |  |
| `message_hash` | `string` | No |  |
| `message_id` | `string` | No |  |

### `Link-View-Additional-Lenza_Meet`
Type: `object`  
Структура линка Зависит от service_type  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `title` | `string` | No |  |

### `Link-View-Additional-Youtube`
Type: `object`  
Структура линка Зависит от service_type  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `author_link` | `string` | No | Ссылка на автора |
| `author_name` | `string` | No | Имя автора |

### `MediaFormatDTO`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | `string` | No |  |
| `width` | `integer` | No |  |
| `height` | `integer` | No |  |

### `Mention`
Type: `object`  
Структура упоминания  
### `Message-Card-Work`
Type: `object`  
### `Message-File`
Type: `object`  
Структура файла в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `created_at` | `integer` | No |  |
| `name` | `string` | No | Имя |
| `mime_type` | `string` | No | Системный тип |
| `type` | `string` | No | Тип файла |
| `url` | `string` | No | Ссылка |
| `width` | `integer` | No | Ширина видео/изображения |
| `height` | `integer` | No | Высота видео/изображения |
| `duration` | `number` | No | Время воспроизведения |
| `size` | `integer` | No | Размер |
| `blur` | `string` | No | Блюр base64 |
| `url_1280` | `string` | No | Ссылка на превью 1280 |
| `url_720` | `string` | No | Ссылка на превью 720 |
| `url_120` | `string` | No | Ссылка на превью 120 |
| `message_hash` | `string` | No |  |
| `user_hash` | `string` | No |  |
| `text` | `string` | No |  |

### `Message-Scheduled`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `attachments` | Array of Object (custom) | No |  |

### `Message-View-Contact`
Type: `object`  
Структура контакта в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `user_hash` | `string` | No |  |

### `Message-View-Meeting`
Type: `object`  
Структура Звонка  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `link` | `string` | No |  |
| `started_at` | `integer` | No |  |
| `ended_at` | `integer` | No |  |

### `Message-View-Notice`
Type: `object`  
Структура ремайндер в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No |  |
| `date` | `integer` | No |  |
| `description` | `string` | No |  |
| `status` | Object | No |  |

### `Message-View-Standard`
Type: `object`  
Структура сообщения базовая  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `hash` | `string` | No |  |
| `tmp_key` | `string` | No | Временный ключ для сопоставления фронту |
| `subject_hash` | `string` | No |  |
| `subject_title` | `string` | No |  |
| `message` | `string` | No |  |
| `created_at_ms` | `integer` | No |  |
| `updated_at_ms` | `integer` | No |  |
| `user` | Array of Object (custom) | No |  |
| `files` | Array of Object (custom) | No |  |
| `links` | Array of Object (custom) | No |  |
| `urls` | Array of Object (custom) | No |  |
| `thread` | Array of Object (custom) | No |  |
| `work` | Array of Object (custom) | No |  |
| `notice` | Array of Object (custom) | No |  |
| `is_delete` | `boolean` | No |  |
| `is_changed` | `boolean` | No |  |
| `is_cancel` | `boolean` | No |  |
| `only_me` | `boolean` | No |  |
| `translate_key` | `string` | No |  |
| `pin` | Array of Object (custom) | No |  |
| `action` | Array of Object (custom) | No |  |
| `type` | `string` | No |  |
| `param` | Array of Object (custom) | No |  |
| `status` | `Ref: Types-Message-Status` | No |  |
| `reactions` | Array of Object (custom) | No |  |
| `forward` | Array of Object (custom) | No |  |
| `reply` | Array of Object (custom) | No |  |
| `sent_to` | Array of Object (custom) | No |  |
| `derived_from` | Array of Object (custom) | No |  |
| `listened_at` | `integer` | No |  |
| `waveform` | Array of Object (custom) | No |  |
| `attachments` | Array of Object (custom) | No |  |
| `tags` | Array of `Ref: Chat-Tag` | No | Теги сообщения |

### `Message-View-WhoRead`
Type: `object`  
Структура кто прочитал сообщение  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `user_hash` | `string` | No |  |
| `created_at` | `integer` | No |  |

### `Message-View-Work`
Type: `object`  
Структура работы в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `project_id` | `integer` | No |  |
| `content` | `string` | No |  |

### `MessageActionButton`
Type: `object`  
Структура кнопок действий в сообщении  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `title` | `string` | No |  |
| `command` | `string` | No |  |
| `color` | `string` | No |  |
| `disabled` | `boolean` | No |  |
| `translate_key` | `string` | No |  |

### `Pay`
Type: `object`  
Pay  
### `Pay-File`
Type: `object`  
Структура файла  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `name` | `string` | No | Имя |
| `mime_type` | `string` | No | Системный тип |
| `url` | `string` | No | Ссылка |
| `size` | `integer` | No | Размер |
| `created_at` | `integer` | No | Идентификатор |

### `Profile`
Type: `object`  
Структура профиля пользователя  
### `Profile-EmojiStatusItem`
Type: `object`  
Структура эмодзи-статус пользователя  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `key` | `string` | No | Ключ статуса для перевода |
| `emoji` | `string` | No | Иконка статуса |
| `title` | `string` | No | Наименование статуса |
| `time_type` | Object | No | Время в секундах активности статуса |
| `time` | `integer` | No | Время в секундах активности статуса |

### `Profile-PauseNotifications-Schedule`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | `Ref: Types-Profile-PauseNotifications-ScheduleType` | No |  |
| `items` | Object | No |  |

### `Profile-PauseNotifications-ScheduleItemTime`
Type: `object`  
### `Profile-PauseNotifications-ScheduleTime`
Type: `object`  
### `Profile-Settings`
Type: `object`  
Структура настроек профиля  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `red_dot` | `boolean` | No | Отображать красную точку если есть непрочитанные сообщения |
| `theme` | Object (auto) | No | Темы |
| `navbar` | Object (home, personal, events, contacts, groups, channels, teams, integrations, works, calendar, meets, superorg, telegram) | No | Левая панель |
| `sidebar` | Object (unread, unread_count, draft, thread, thread_count, archive, active_thread, pin_system_folders) | No | Боковое меню(левая панель) |
| `sort` | `Ref: Types-Profile-Settings-Sort` | No |  |
| `show` | `Ref: Types-Profile-Settings-Show` | No |  |
| `advanced` | Object (show_avatar_channel, show_avatar_private_chat, display_chat_mention_list_up, display_chat_muted_list_up, post_private_chat_online_section_up, post_external_private_chat_other_section, separate_section_opened_closed_channel, send_message_by_enter, offline_indicator) | No | Другие настройки |
| `notification` | Object (is_desktop, is_mobile, only, chat, outcoming_sound, activity, counters) | No | Оповещения |
| `web` | Object (theme, home, private, sort, show, chat, sound_scheme) | No | Отображение чатов/сообщений в вебе |
| `mobile` | Object (theme, home, private, sort, show, chat, sound_scheme) | No | Отображение чатов/сообщений в мобилке |
| `privacy_settings` | Object (who_can_call_you, who_see_location, who_can_dm) | No | Настройки приватности |
| `version` | `integer` | No | Версия настроек |

### `Search-View-Contact`
Type: `object`  
Структура контакта в поиске  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `login` | `string` | No |  |
| `domain` | `string` | No |  |
| `name` | `string` | No |  |
| `surname` | `string` | No |  |
| `nickname` | `string` | No |  |

### `Search-View-File`
Type: `object`  
Структура файла в поиске  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `filename` | `string` | No |  |
| `created_at` | `integer` | No |  |
| `size` | `integer` | No |  |
| `type` | Object | No |  |
| `preview` | `string` | No |  |
| `url` | `string` | No |  |
| `subject_hash` | `string` | No |  |
| `subject_type` | `Ref: Types-Chat-Type` | No |  |

### `Search-View-Message`
Type: `object`  
Структура сообщения в поиске  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No |  |
| `hash` | `string` | No |  |
| `message` | `string` | No |  |
| `created_at` | `integer` | No |  |
| `user_hash` | `string` | No |  |
| `subject_hash` | `string` | No |  |
| `subject_title` | `string` | No |  |
| `subject_type` | `Ref: Types-Chat-Type` | No |  |
| `subject_avatar` | `string` | No |  |
| `parent_subject_hash` | `string` | No |  |

### `Setting-Name`
Type: `string`  
Имена настроек  
### `SsoConfigOidcDTO`
Type: `object`  
### `SsoConfigSamlDTO`
Type: `object`  
### `SsoDTO`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | id |
| `company_id` | `integer` | No | company_id |
| `created_at` | `integer` | No | Дата создания |
| `updated_at` | `integer` | No | Когда обновили |
| `type` | `string` | No | Тип |
| `title` | `string` | No | Заголовок |
| `status` | `string` | No | Статус |
| `config` | Object | No |  |
| `email_domains` | Array of  | No | Домены почт |
| `enable_user_creation` | `boolean` | No | Создание пользователя |

### `StickerDTO`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | ID |
| `created_at` | `integer` | No | Дата создания |
| `created_by` | `string` | No | Кто создал |
| `publicated_at` | `integer` | No | Дата публикации |
| `title` | `string` | No | Заголовок |
| `private` | `boolean` | No | Приватный или публичный |
| `type` | `string` | No | Тип |
| `format` | `string` | No | Формат |
| `link` | `string` | No | Ссылка |
| `cover` | `string` | No | Обложка |
| `items` | Array of `Ref: StickerItemDTO` | No | Список |

### `StickerItemDTO`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | ID |
| `emoji` | `string` | No | Эмодзи |
| `position` | `number` | No | Позиция |
| `width` | `integer` | No | Ширина |
| `height` | `integer` | No | Высота |
| `size` | `integer` | No | Вес в кб |
| `cover` | `boolean` | No | Обложка |
| `url` | `string` | No | Файл |

### `Storage-File`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `created_at` | `integer` | No |  |
| `name` | `string` | No | Имя |
| `mime_type` | `string` | No | Системный тип |
| `type` | `string` | No | Тип файла |
| `url` | `string` | No | Ссылка |
| `width` | `integer` | No | Ширина видео/изображения |
| `height` | `integer` | No | Высота видео/изображения |
| `duration` | `number` | No | Время воспроизведения |
| `size` | `integer` | No | Размер |
| `blur` | `string` | No | Блюр base64 |
| `url_1280` | `string` | No | Ссылка на превью 1280 |
| `url_720` | `string` | No | Ссылка на превью 720 |
| `url_120` | `string` | No | Ссылка на превью 120 |
| `sheet_id` | `string` | No |  |

### `Storage-Folder`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `created_at` | `integer` | No | Дата создания |
| `title` | `string` | No | Заголовок |
| `position` | `number` | No | Сортировка |

### `Storage-Sheet`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `created_at` | `integer` | No | Дата создания |
| `title` | `string` | No | Заголовок |
| `position` | `number` | No | Сортировка |

### `Team`
Type: `object`  
### `Thread-View-All`
Type: `object`  
Обычная структура списка тредов  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No | Идентификатор |
| `title` | `string` | No | Наименование |
| `updated_at` | `integer` | No | Дата обновления |
| `reactions` | `boolean` | No |  |
| `count_unread` | `integer` | No | Кол-во новых сообщений |
| `count_unread_alpha` | `integer` | No | Кол-во новых сообщений Упоминаний |
| `message_last` | Object | No |  |
| `source` | Object | No |  |
| `last_message_at` | `integer` | No |  |

### `Thread-View-Message-Source`
Type: `object`  
Структура сообщения родителя в треде  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `integer` | No | Идентификатор тредсообразующего сообщения |
| `hash` | `string` | No | Новый идентификатор тредсообразующего сообщения |
| `subject_hash` | `string` | No | Идентификатор чата в котором расположено тредсообразующее сообщение |
| `subject_title` | `string` | No | Наименование чата в котором расположено тредсообразующее сообщение |
| `subject_type` | Object | No | Тип чата в котором расположено тредсообразующее сообщение |
| `subject_avatar` | `string` | No | Аватарка чата в котором расположено тредсообразующее сообщение |
| `message` | `string` | No | Содержимое тредсообразющего сообщения |
| `message_user_hash` | `string` | No | Владелец тредсообразующего сообщения |
| `message_kind` | Array of `Ref: Types-Chat-View-MessageKind` | No |  |
| `work_id` | `integer` | No | Идентификатор работы |
| `files_count` | `integer` | No |  |

### `Thread-View-Topic`
Type: `object`  
Структура треда как топик  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `title` | `string` | No |  |
| `updated_at` | `integer` | No |  |
| `count_unread` | `integer` | No |  |
| `count_replies` | `integer` | No |  |
| `messages` | Array of `Ref: Message-View-Standard` | No |  |
| `source` | Object | No |  |
| `last_message_at` | `integer` | No |  |
| `message_parent` | Array of Object (custom) | No |  |
| `last_read_at_ms` | `integer` | No | Дата последний прочитки |

### `Types-Arena-Role-Type`
Type: `string`  
Роль  
### `Types-Arena-Section-Type`
Type: `string`  
### `Types-Arena-User-Status`
Type: `string`  
### `Types-Bookmark-Type`
Type: `string`  
### `Types-Bot-Type`
Type: `string`  
Список ботов  
### `Types-Calendar-Access-Type`
Type: `string`  
Тип доступа к календарю  
### `Types-Calendar-Item-Access-Status`
Type: `string`  
Статус доступа к позиции календаря  
### `Types-Calendar-Item-Type`
Type: `string`  
Тип позиции календаря  
### `Types-Calendar-Item-Which-Edit`
Type: `string`  
Какие позиции календаря поправить  
### `Types-Calendar-View-Type`
Type: `string`  
Тип отображения календаря  
### `Types-Chat-Activity-Type`
Type: `string`  
### `Types-Chat-Channel-Type`
Type: `string`  
Тип канала  
### `Types-Chat-List-Settings-View`
Type: `string`  
Вид отображения чатов  
### `Types-Chat-List-View`
Type: `string`  
Вид отображения списка чатов  
### `Types-Chat-Message-View`
Type: `string`  
Вид отображения сообщений  
### `Types-Chat-Notification-Sound`
Type: `string`  
Список оповещений для чатов  
### `Types-Chat-Notification-Type`
Type: `string`  
Тип оповещений для чата  
### `Types-Chat-Settings-MessageContentModeration`
Type: `string`  
Модерация нежелательной лексики в канале. INHERIT - наследовать настройку рабочей области, OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется  
### `Types-Chat-Settings-MessageToxicityModeration`
Type: `string`  
Асинхронная ML-модерация токсичности/оскорблений в канале (Stage 2). INHERIT - наследовать настройку рабочей области, OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании  
### `Types-Chat-Settings-Notification-Type`
Type: `string`  
Тип оповещения  
### `Types-Chat-Settings-SlowMode`
Type: `string`  
Медленный режим канала. Участник не может создавать более 1 сообщения и более 1 треда в течении выбранного интервала. OFF - выключено  
### `Types-Chat-Settings-WhoCanArchiveChannel`
Type: `string`  
Кто может архивировать канал  
### `Types-Chat-Settings-WhoCanArchiveGroup`
Type: `string`  
Кто может архивировать группу  
### `Types-Chat-Settings-WhoWriteMessageInChannel`
Type: `string`  
Кто может писать сообщения в канал  
### `Types-Chat-Settings-WriteMessageThreadWho`
Type: `string`  
Кто может писать комментарии  
### `Types-Chat-Settings-WriteMessageWho`
Type: `string`  
Кто может писать сообщения  
### `Types-Chat-Type`
Type: `string`  
Список возможных типов чата  
### `Types-Chat-User-Event`
Type: `string`  
Событие пользователя в чате  
### `Types-Chat-User-Role`
Type: `string`  
Роль пользователя в чате  
### `Types-Chat-View-MessageKind`
Type: `string`  
### `Types-Chat-View-MessageStatus`
Type: `string`  
### `Types-Code-Type`
Type: `string`  
### `Types-Company-EmojiStatusBase`
Type: `string`  
### `Types-Company-Notify-New-User`
Type: `string`  
Кому отсылать уведомления о новом пользователе  
### `Types-Company-Section-Type`
Type: `string`  
Тип раздела  
### `Types-Company-Settings-AvailableUsersInGlobalSearch`
Type: `string`  
### `Types-Company-Settings-EnableIntegration`
Type: `string`  
### `Types-Company-Settings-MessageContentModeration`
Type: `string`  
Модерация нежелательной лексики в каналах рабочей области. OFF - нет модерации, MASK - мат маскируется звёздочками, BLOCK - создание сообщения блокируется  
### `Types-Company-Settings-MessageToxicityModeration`
Type: `string`  
Асинхронная ML-модерация токсичности/оскорблений в каналах рабочей области (Stage 2). OFF - выключена, DETECT - сообщение проверяется постфактум и скрывается при срабатывании  
### `Types-Company-Settings-NotificationNewUserInCompany`
Type: `string`  
### `Types-Company-Settings-ViewContactBookCompany`
Type: `string`  
### `Types-Company-Settings-ViewContactBookOrganization`
Type: `string`  
### `Types-Company-Settings-WhoCanAddUsersInGroupOrChannel`
Type: `string`  
### `Types-Company-Settings-WhoCanArchiveChannel`
Type: `string`  
Кто может архивировать канал  
### `Types-Company-Settings-WhoCanArchiveGroup`
Type: `string`  
Кто может архивировать группа  
### `Types-Company-Settings-WhoCanCallInChannel`
Type: `string`  
### `Types-Company-Settings-WhoCanCallInGroup`
Type: `string`  
### `Types-Company-Settings-WhoCanCreateChannel`
Type: `string`  
### `Types-Company-Settings-WhoCanCreateGroup`
Type: `string`  
### `Types-Company-Settings-WhoCanCreateTeam`
Type: `string`  
### `Types-Company-Settings-WhoCanCreateVoiceChannel`
Type: `string`  
### `Types-Company-Settings-WhoCanCreateVoiceGroup`
Type: `string`  
### `Types-Company-Settings-WhoCanInviteUser`
Type: `string`  
### `Types-Company-Settings-WhoCanInviteUser-Admission`
Type: `string`  
### `Types-Company-Settings-WhoWriteMessageInChannel`
Type: `string`  
Кто может писать сообщения в канал  
### `Types-Company-Tariff-Type`
Type: `string`  
Список возможных тарифов  
### `Types-Contact-Status`
Type: `string`  
Статус контакта  
### `Types-Contact-Type`
Type: `string`  
Тип контакта  
### `Types-Email-Type`
Type: `string`  
Тип письма  
### `Types-File-Server`
Type: `string`  
Сервер хранения файлов  
### `Types-File-Sort`
Type: `string`  
Доступная сортировка по файлам  
### `Types-File-Type`
Type: `string`  
Список типов файлов  
### `Types-Integration-Google-Calendar-Daily-Notification-Type`
Type: `string`  
Тип оповещения по гугл календарю  
### `Types-Integration-Type`
Type: `string`  
Тип интеграции  
### `Types-Integration-Visibility-Type`
Type: `string`  
### `Types-Integration-Webhook-Gitlab-ObjectKind`
Type: `string`  
Тип интеграции  
### `Types-Lang-Name`
Type: `string`  
Язык наименование  
### `Types-Link-Service-Type`
Type: `string`  
Типы сервисов  
### `Types-Link-Sort`
Type: `string`  
Доступная сортировка по линкам  
### `Types-Login-Type`
Type: `string`  
### `Types-Message-Card-Key`
Type: `string`  
### `Types-Message-Status`
Type: `string`  
Статус сообщения  
### `Types-Message-StringToObjectEntityMentionType`
Type: `string`  
### `Types-Message-System`
Type: `string`  
### `Types-Message-Template-Key`
Type: `string`  
### `Types-Message-Translate`
Type: `string`  
Список возможных переводов сообщений в чате  
### `Types-Message-Type`
Type: `string`  
Тип сообщения  
### `Types-Notice-Status`
Type: `string`  
Статус оповещения  
### `Types-Notification`
Type: `string`  
Тип оповещения  
### `Types-Notification-Type`
Type: `string`  
Тип оповещения  
### `Types-Pay-Company-Tariff`
Type: `string`  
### `Types-Pay-Payment-Method`
Type: `string`  
### `Types-Pay-Period`
Type: `string`  
Интервал оплаты  
### `Types-Pay-Status`
Type: `string`  
### `Types-Pay-Type`
Type: `string`  
Тип оплаты  
### `Types-Pay-User-Tariff`
Type: `string`  
### `Types-Profile-Color`
Type: `string`  
### `Types-Profile-EmojiStatusTime`
Type: `string`  
### `Types-Profile-OfflineMode`
Type: `string`  
### `Types-Profile-PauseNotifications-ScheduleType`
Type: `string`  
### `Types-Profile-PauseNotifications-Time`
Type: `string`  
### `Types-Profile-Settings-Device`
Type: `string`  
### `Types-Profile-Settings-Home-Sort`
Type: `string`  
### `Types-Profile-Settings-Notification-Only`
Type: `string`  
### `Types-Profile-Settings-Private-Sort`
Type: `string`  
### `Types-Profile-Settings-Show`
Type: `string`  
### `Types-Profile-Settings-Sort`
Type: `string`  
### `Types-Profile-Settings-SoundScheme`
Type: `string`  
### `Types-Profile-Settings-VoiceVideo-AudioNoiseReduction`
Type: `string`  
### `Types-Profile-Settings-VoiceVideo-CallBgCard`
Type: `string`  
### `Types-Profile-Settings-VoiceVideo-InputMode`
Type: `string`  
### `Types-Profile-Settings-VoiceVideo-PipMode`
Type: `string`  
### `Types-Profile-Settings-Who-Can`
Type: `string`  
Кто может  
### `Types-Redis-Event`
Type: `string`  
Тип оповещения  
### `Types-Search-Type`
Type: `string`  
Тип  
### `Types-Section-Show`
Type: `string`  
Тип отображение  
### `Types-Section-Sort`
Type: `string`  
Тип сортировки  
### `Types-Section-Type`
Type: `string`  
Тип раздела  
### `Types-Sso-Status`
Type: `string`  
Статус  
### `Types-Sso-Type`
Type: `string`  
Тип  
### `Types-Sticker-Format`
Type: `string`  
### `Types-Sticker-Type`
Type: `string`  
### `Types-Storage-Role`
Type: `string`  
### `Types-Team-Type`
Type: `string`  
Тип команды  
### `Types-Theme-Mode`
Type: `string`  
Цветовой режим темы  
### `Types-Theme-Name`
Type: `string`  
Список тем  
### `Types-Thread-Show`
Type: `string`  
Тип отображение  
### `Types-Thread-View-Message`
Type: `string`  
Отображение сообщений в треде  
### `Types-Time`
Type: `string`  
### `Types-User-Company-Role`
Type: `string`  
Роль пользователя в компании  
### `Types-User-Global-Search`
Type: `string`  
Доступность в поиске  
### `Types-User-Role`
Type: `string`  
Роль пользователя  
### `Types-User-Status`
Type: `string`  
Список возможных статусов пользователя  
### `Types-User-Who-Can-Call-You`
Type: `string`  
Кто может позвонить Вам  
### `Types-User-Who-Can-DM`
Type: `string`  
Кто может писать в приватку  
### `Types-User-Who-Can-Write-You`
Type: `string`  
### `Types-User-Who-See-Birthday`
Type: `string`  
Кто может видеть дату рождения  
### `Types-User-Who-See-Email`
Type: `string`  
Кто может видеть email  
### `Types-User-Who-See-Location`
Type: `string`  
Кто может видеть location  
### `Types-User-Who-See-Phone`
Type: `string`  
Кто может видеть номер телефона  
### `Types-Work-Event-Type`
Type: `string`  
Тип  
### `Types-Work-History-Type`
Type: `string`  
Тип истории  
### `Types-Work-Item-Column-Sorting`
Type: `string`  
Наименование стобцов с списке работ для сортировки  
### `Types-Work-Project-Access-Type`
Type: `string`  
Тип доступа к проекту  
### `Types-Work-Project-Type`
Type: `string`  
Тип проекта  
### `User`
Type: `object`  
Структура пользователя  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `avatars` | Array of `Ref: User-Avatars` | No |  |

### `User-Avatars`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `active` | `boolean` | No |  |

### `User-Short`
Type: `object`  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `hash` | `string` | No |  |
| `name` | `string` | No |  |
| `surname` | `string` | No |  |

### `Work-Event-Item`
Type: `object`  
Структура  
### `Work-Event-Watcher-Item`
Type: `object`  
Структура  
### `Work-History-Item`
Type: `object`  
Структура истории работы  
### `Work-Item-File`
Type: `object`  
Структура файла  
| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `id` | `string` | No | Идентификатор |
| `name` | `string` | No | Имя |
| `mime_type` | `string` | No | Системный тип |
| `type` | `string` | No | Тип файла |
| `url` | `string` | No | Ссылка |
| `width` | `integer` | No | Ширина видео/изображения |
| `height` | `integer` | No | Высота видео/изображения |
| `duration` | `number` | No | Время воспроизведения |
| `size` | `integer` | No | Размер |
| `blur` | `string` | No | Блюр base64 |
| `url_1280` | `string` | No | Ссылка на превью 1280 |
| `url_720` | `string` | No | Ссылка на превью 720 |
| `url_120` | `string` | No | Ссылка на превью 120 |
| `created_at` | `integer` | No | Идентификатор |

### `Work-Project-Avatar`
Type: `object`  