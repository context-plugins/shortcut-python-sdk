<!-- Generated file — do not edit; regenerated with the SDK. -->

# EntityTemplates — operations

Accessor: `client.entity_templates` · Source: `shortcut_software/apis/entity_templates.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.entity_templates.create_entity_template

- **Route**: `POST /api/v3/entity-templates`
- **Auth**: `api_token`
- **Signature**: `def create_entity_template(body: ApiV3EntityTemplatesRequest | ApiV3EntityTemplatesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3EntityTemplatesResponse`
- **Returns (raw)**: `ApiResult[ApiV3EntityTemplatesResponse, CreateEntityTemplateErrorBody]`
- **Error**: `CreateEntityTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EntityTemplatesRequest` | `shortcut_software/models/api_v3_entity_templates_request.py` |
| `ApiV3EntityTemplatesRequestDict` | `shortcut_software/models/api_v3_entity_templates_request.py` |
| `ApiV3EntityTemplatesResponse` | `shortcut_software/models/api_v3_entity_templates_response.py` |
| `CreateEntityTemplateErrorBody` | `shortcut_software/errors/create_entity_template_error.py` |

### client.entity_templates.delete_entity_template

- **Route**: `DELETE /api/v3/entity-templates/{entity-template-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_entity_template(entity_template_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_template_public_id`
- **Params**: `entity_template_public_id` — path `entity-template-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEntityTemplateErrorBody]`
- **Error**: `DeleteEntityTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEntityTemplateErrorBody` | `shortcut_software/errors/delete_entity_template_error.py` |

### client.entity_templates.disable_story_templates

- **Route**: `PUT /api/v3/entity-templates/disable`
- **Auth**: `api_token`
- **Signature**: `def disable_story_templates(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableStoryTemplatesErrorBody]`
- **Error**: `DisableStoryTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DisableStoryTemplatesErrorBody` | `shortcut_software/errors/disable_story_templates_error.py` |

### client.entity_templates.enable_story_templates

- **Route**: `PUT /api/v3/entity-templates/enable`
- **Auth**: `api_token`
- **Signature**: `def enable_story_templates(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableStoryTemplatesErrorBody]`
- **Error**: `EnableStoryTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `EnableStoryTemplatesErrorBody` | `shortcut_software/errors/enable_story_templates_error.py` |

### client.entity_templates.get_entity_template

- **Route**: `GET /api/v3/entity-templates/{entity-template-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_entity_template(entity_template_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_template_public_id`
- **Params**: `entity_template_public_id` — path `entity-template-public-id`
- **Returns (parsed)**: `ApiV3EntityTemplatesResponse`
- **Returns (raw)**: `ApiResult[ApiV3EntityTemplatesResponse, GetEntityTemplateErrorBody]`
- **Error**: `GetEntityTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EntityTemplatesResponse` | `shortcut_software/models/api_v3_entity_templates_response.py` |
| `GetEntityTemplateErrorBody` | `shortcut_software/errors/get_entity_template_error.py` |

### client.entity_templates.list_entity_templates

- **Route**: `GET /api/v3/entity-templates`
- **Auth**: `api_token`
- **Signature**: `def list_entity_templates(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[EntityTemplate]`
- **Returns (raw)**: `ApiResult[list[EntityTemplate], ListEntityTemplatesErrorBody]`
- **Error**: `ListEntityTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTemplate` | `shortcut_software/models/entity_template.py` |
| `ListEntityTemplatesErrorBody` | `shortcut_software/errors/list_entity_templates_error.py` |

### client.entity_templates.update_entity_template

- **Route**: `PUT /api/v3/entity-templates/{entity-template-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_entity_template(entity_template_public_id: UUID, body: ApiV3EntityTemplatesRequestUpdateEntityTemplate | ApiV3EntityTemplatesRequestUpdateEntityTemplateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_template_public_id`, `body`
- **Params**: `entity_template_public_id` — path `entity-template-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3EntityTemplatesResponse`
- **Returns (raw)**: `ApiResult[ApiV3EntityTemplatesResponse, UpdateEntityTemplateErrorBody]`
- **Error**: `UpdateEntityTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3EntityTemplatesRequestUpdateEntityTemplate` | `shortcut_software/models/api_v3_entity_templates_request_update_entity_template.py` |
| `ApiV3EntityTemplatesRequestUpdateEntityTemplateDict` | `shortcut_software/models/api_v3_entity_templates_request_update_entity_template.py` |
| `ApiV3EntityTemplatesResponse` | `shortcut_software/models/api_v3_entity_templates_response.py` |
| `UpdateEntityTemplateErrorBody` | `shortcut_software/errors/update_entity_template_error.py` |

