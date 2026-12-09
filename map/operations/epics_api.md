<!-- Generated file — do not edit; regenerated with the SDK. -->

# EpicsApi — operations

Accessor: `client.epics_api` · Source: `shortcut_software/apis/epics_api.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.epics_api.create_epic

- **Route**: `POST /api/v3/epics`
- **Auth**: `api_token`
- **Signature**: `def create_epic(body: CreateEpic | CreateEpicDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsResponse, CreateEpicErrorBody]`
- **Error**: `CreateEpicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateEpic` | `shortcut_software/models/create_epic.py` |
| `CreateEpicDict` | `shortcut_software/models/create_epic.py` |
| `ApiV3EpicsResponse` | `shortcut_software/models/api_v3_epics_response.py` |
| `CreateEpicErrorBody` | `shortcut_software/errors/create_epic_error.py` |

### client.epics_api.create_epic_comment

- **Route**: `POST /api/v3/epics/{epic-public-id}/comments`
- **Auth**: `api_token`
- **Signature**: `def create_epic_comment(epic_public_id: int, body: CreateEpicComment | CreateEpicCommentDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `body`
- **Params**: `epic_public_id` — path `epic-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsCommentsResponse, CreateEpicCommentErrorBody]`
- **Error**: `CreateEpicCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateEpicComment` | `shortcut_software/models/create_epic_comment.py` |
| `CreateEpicCommentDict` | `shortcut_software/models/create_epic_comment.py` |
| `ApiV3EpicsCommentsResponse` | `shortcut_software/models/api_v3_epics_comments_response.py` |
| `CreateEpicCommentErrorBody` | `shortcut_software/errors/create_epic_comment_error.py` |

### client.epics_api.create_epic_comment_comment

- **Route**: `POST /api/v3/epics/{epic-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def create_epic_comment_comment(epic_public_id: int, comment_public_id: int, body: CreateCommentComment | CreateCommentCommentDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `comment_public_id`, `body`
- **Params**: `epic_public_id` — path `epic-public-id` · `comment_public_id` — path `comment-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsCommentsResponse, CreateEpicCommentCommentErrorBody]`
- **Error**: `CreateEpicCommentCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCommentComment` | `shortcut_software/models/create_comment_comment.py` |
| `CreateCommentCommentDict` | `shortcut_software/models/create_comment_comment.py` |
| `ApiV3EpicsCommentsResponse` | `shortcut_software/models/api_v3_epics_comments_response.py` |
| `CreateEpicCommentCommentErrorBody` | `shortcut_software/errors/create_epic_comment_comment_error.py` |

### client.epics_api.create_epic_health

- **Route**: `POST /api/v3/epics/{epic-public-id}/health`
- **Auth**: `api_token`
- **Signature**: `def create_epic_health(epic_public_id: int, body: CreateEpicHealth | CreateEpicHealthDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `body`
- **Params**: `epic_public_id` — path `epic-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsHealthResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsHealthResponse, CreateEpicHealthErrorBody]`
- **Error**: `CreateEpicHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateEpicHealth` | `shortcut_software/models/create_epic_health.py` |
| `CreateEpicHealthDict` | `shortcut_software/models/create_epic_health.py` |
| `ApiV3EpicsHealthResponse` | `shortcut_software/models/api_v3_epics_health_response.py` |
| `CreateEpicHealthErrorBody` | `shortcut_software/errors/create_epic_health_error.py` |

### client.epics_api.delete_epic

- **Route**: `DELETE /api/v3/epics/{epic-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_epic(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEpicErrorBody]`
- **Error**: `DeleteEpicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEpicErrorBody` | `shortcut_software/errors/delete_epic_error.py` |

### client.epics_api.delete_epic_comment

- **Route**: `DELETE /api/v3/epics/{epic-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_epic_comment(epic_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `comment_public_id`
- **Params**: `epic_public_id` — path `epic-public-id` · `comment_public_id` — path `comment-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEpicCommentErrorBody]`
- **Error**: `DeleteEpicCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEpicCommentErrorBody` | `shortcut_software/errors/delete_epic_comment_error.py` |

### client.epics_api.get_epic

- **Route**: `GET /api/v3/epics/{epic-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_epic(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `ApiV3EpicsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsResponse, GetEpicErrorBody]`
- **Error**: `GetEpicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EpicsResponse` | `shortcut_software/models/api_v3_epics_response.py` |
| `GetEpicErrorBody` | `shortcut_software/errors/get_epic_error.py` |

### client.epics_api.get_epic_comment

- **Route**: `GET /api/v3/epics/{epic-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_epic_comment(epic_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `comment_public_id`
- **Params**: `epic_public_id` — path `epic-public-id` · `comment_public_id` — path `comment-public-id`
- **Returns (parsed)**: `ApiV3EpicsCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsCommentsResponse, GetEpicCommentErrorBody]`
- **Error**: `GetEpicCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EpicsCommentsResponse` | `shortcut_software/models/api_v3_epics_comments_response.py` |
| `GetEpicCommentErrorBody` | `shortcut_software/errors/get_epic_comment_error.py` |

### client.epics_api.get_epic_health

- **Route**: `GET /api/v3/epics/{epic-public-id}/health`
- **Auth**: `api_token`
- **Signature**: `def get_epic_health(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `ApiV3EpicsHealthResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsHealthResponse, GetEpicHealthErrorBody]`
- **Error**: `GetEpicHealthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EpicsHealthResponse` | `shortcut_software/models/api_v3_epics_health_response.py` |
| `GetEpicHealthErrorBody` | `shortcut_software/errors/get_epic_health_error.py` |

### client.epics_api.list_epic_comments

- **Route**: `GET /api/v3/epics/{epic-public-id}/comments`
- **Auth**: `api_token`
- **Signature**: `def list_epic_comments(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `list[ThreadedComment]`
- **Returns (raw)**: `ApiResult[list[ThreadedComment], ListEpicCommentsErrorBody]`
- **Error**: `ListEpicCommentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ThreadedComment` | `shortcut_software/models/threaded_comment.py` |
| `ListEpicCommentsErrorBody` | `shortcut_software/errors/list_epic_comments_error.py` |

### client.epics_api.list_epic_documents

- **Route**: `GET /api/v3/epics/{epic-public-id}/documents`
- **Auth**: `api_token`
- **Signature**: `def list_epic_documents(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `list[DocSlim]`
- **Returns (raw)**: `ApiResult[list[DocSlim], ListEpicDocumentsErrorBody]`
- **Error**: `ListEpicDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DocSlim` | `shortcut_software/models/doc_slim.py` |
| `ListEpicDocumentsErrorBody` | `shortcut_software/errors/list_epic_documents_error.py` |

### client.epics_api.list_epic_healths

- **Route**: `GET /api/v3/epics/{epic-public-id}/health-history`
- **Auth**: `api_token`
- **Signature**: `def list_epic_healths(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `list[Health]`
- **Returns (raw)**: `ApiResult[list[Health], ListEpicHealthsErrorBody]`
- **Error**: `ListEpicHealthsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `Health` | `shortcut_software/models/health.py` |
| `ListEpicHealthsErrorBody` | `shortcut_software/errors/list_epic_healths_error.py` |

### client.epics_api.list_epic_stories

- **Route**: `GET /api/v3/epics/{epic-public-id}/stories`
- **Auth**: `api_token`
- **Signature**: `def list_epic_stories(epic_public_id: int, *, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`
- **Params**: `epic_public_id` — path `epic-public-id` · `includes_description` — query
- **Returns (parsed)**: `list[StorySlim]`
- **Returns (raw)**: `ApiResult[list[StorySlim], ListEpicStoriesErrorBody]`
- **Error**: `ListEpicStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `StorySlim` | `shortcut_software/models/story_slim.py` |
| `ListEpicStoriesErrorBody` | `shortcut_software/errors/list_epic_stories_error.py` |

### client.epics_api.list_epics

- **Route**: `GET /api/v3/epics`
- **Auth**: `api_token`
- **Signature**: `def list_epics(*, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `includes_description` — query
- **Returns (parsed)**: `list[EpicSlim]`
- **Returns (raw)**: `ApiResult[list[EpicSlim], ListEpicsErrorBody]`
- **Error**: `ListEpicsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `EpicSlim` | `shortcut_software/models/epic_slim.py` |
| `ListEpicsErrorBody` | `shortcut_software/errors/list_epics_error.py` |

### client.epics_api.list_epics_paginated

- **Route**: `GET /api/v3/epics/paginated`
- **Auth**: `api_token`
- **Signature**: `def list_epics_paginated(*, includes_description: bool | None = None, page: int | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `includes_description` — query · `page` — query · `page_size` — query
- **Returns (parsed)**: `ApiV3EpicsPaginatedResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsPaginatedResponse, ListEpicsPaginatedErrorBody]`
- **Error**: `ListEpicsPaginatedErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EpicsPaginatedResponse` | `shortcut_software/models/api_v3_epics_paginated_response.py` |
| `ListEpicsPaginatedErrorBody` | `shortcut_software/errors/list_epics_paginated_error.py` |

### client.epics_api.update_epic

- **Route**: `PUT /api/v3/epics/{epic-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_epic(epic_public_id: int, body: UpdateEpic | UpdateEpicDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `body`
- **Params**: `epic_public_id` — path `epic-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsResponse, UpdateEpicErrorBody]`
- **Error**: `UpdateEpicErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateEpic` | `shortcut_software/models/update_epic.py` |
| `UpdateEpicDict` | `shortcut_software/models/update_epic.py` |
| `ApiV3EpicsResponse` | `shortcut_software/models/api_v3_epics_response.py` |
| `UpdateEpicErrorBody` | `shortcut_software/errors/update_epic_error.py` |

### client.epics_api.update_epic_comment

- **Route**: `PUT /api/v3/epics/{epic-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_epic_comment(epic_public_id: int, comment_public_id: int, body: UpdateComment | UpdateCommentDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `epic_public_id`, `comment_public_id`, `body`
- **Params**: `epic_public_id` — path `epic-public-id` · `comment_public_id` — path `comment-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EpicsCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3EpicsCommentsResponse, UpdateEpicCommentErrorBody]`
- **Error**: `UpdateEpicCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateComment` | `shortcut_software/models/update_comment.py` |
| `UpdateCommentDict` | `shortcut_software/models/update_comment.py` |
| `ApiV3EpicsCommentsResponse` | `shortcut_software/models/api_v3_epics_comments_response.py` |
| `UpdateEpicCommentErrorBody` | `shortcut_software/errors/update_epic_comment_error.py` |

