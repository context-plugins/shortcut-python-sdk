<!-- Generated file — do not edit; regenerated with the SDK. -->

# Categories — operations

Accessor: `client.categories` · Source: `shortcut_software/apis/categories.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.categories.create_category

- **Route**: `POST /api/v3/categories`
- **Auth**: `api_token`
- **Signature**: `def create_category(body: CreateCategory | CreateCategoryDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3CategoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3CategoriesResponse, CreateCategoryErrorBody]`
- **Error**: `CreateCategoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateCategory` | `shortcut_software/models/create_category.py` |
| `CreateCategoryDict` | `shortcut_software/models/create_category.py` |
| `ApiV3CategoriesResponse` | `shortcut_software/models/api_v3_categories_response.py` |
| `CreateCategoryErrorBody` | `shortcut_software/errors/create_category_error.py` |

### client.categories.delete_category

- **Route**: `DELETE /api/v3/categories/{category-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_category(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `category_public_id`
- **Params**: `category_public_id` — path `category-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCategoryErrorBody]`
- **Error**: `DeleteCategoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCategoryErrorBody` | `shortcut_software/errors/delete_category_error.py` |

### client.categories.get_category

- **Route**: `GET /api/v3/categories/{category-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_category(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `category_public_id`
- **Params**: `category_public_id` — path `category-public-id`
- **Returns (parsed)**: `ApiV3CategoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3CategoriesResponse, GetCategoryErrorBody]`
- **Error**: `GetCategoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3CategoriesResponse` | `shortcut_software/models/api_v3_categories_response.py` |
| `GetCategoryErrorBody` | `shortcut_software/errors/get_category_error.py` |

### client.categories.list_categories

- **Route**: `GET /api/v3/categories`
- **Auth**: `api_token`
- **Signature**: `def list_categories(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Category]`
- **Returns (raw)**: `ApiResult[list[Category], ListCategoriesErrorBody]`
- **Error**: `ListCategoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `Category` | `shortcut_software/models/category.py` |
| `ListCategoriesErrorBody` | `shortcut_software/errors/list_categories_error.py` |

### client.categories.list_category_milestones

- **Route**: `GET /api/v3/categories/{category-public-id}/milestones`
- **Auth**: `api_token`
- **Signature**: `def list_category_milestones(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `category_public_id`
- **Params**: `category_public_id` — path `category-public-id`
- **Returns (parsed)**: `list[Milestone]`
- **Returns (raw)**: `ApiResult[list[Milestone], ListCategoryMilestonesErrorBody]`
- **Error**: `ListCategoryMilestonesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `Milestone` | `shortcut_software/models/milestone.py` |
| `ListCategoryMilestonesErrorBody` | `shortcut_software/errors/list_category_milestones_error.py` |

### client.categories.list_category_objectives

- **Route**: `GET /api/v3/categories/{category-public-id}/objectives`
- **Auth**: `api_token`
- **Signature**: `def list_category_objectives(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `category_public_id`
- **Params**: `category_public_id` — path `category-public-id`
- **Returns (parsed)**: `list[Milestone]`
- **Returns (raw)**: `ApiResult[list[Milestone], ListCategoryObjectivesErrorBody]`
- **Error**: `ListCategoryObjectivesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `Milestone` | `shortcut_software/models/milestone.py` |
| `ListCategoryObjectivesErrorBody` | `shortcut_software/errors/list_category_objectives_error.py` |

### client.categories.update_category

- **Route**: `PUT /api/v3/categories/{category-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_category(category_public_id: int, body: UpdateCategory | UpdateCategoryDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `category_public_id`, `body`
- **Params**: `category_public_id` — path `category-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3CategoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3CategoriesResponse, UpdateCategoryErrorBody]`
- **Error**: `UpdateCategoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateCategory` | `shortcut_software/models/update_category.py` |
| `UpdateCategoryDict` | `shortcut_software/models/update_category.py` |
| `ApiV3CategoriesResponse` | `shortcut_software/models/api_v3_categories_response.py` |
| `UpdateCategoryErrorBody` | `shortcut_software/errors/update_category_error.py` |

