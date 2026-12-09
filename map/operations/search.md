<!-- Generated file — do not edit; regenerated with the SDK. -->

# Search — operations

Accessor: `client.search` · Source: `shortcut_software/apis/search.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.search.search

- **Route**: `GET /api/v3/search`
- **Auth**: `api_token`
- **Signature**: `def search(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchResponse, SearchErrorBody]`
- **Error**: `SearchErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3Search400ErrorSearch` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchResponse` | `shortcut_software/models/api_v3_search_response.py` |
| `SearchErrorBody` | `shortcut_software/errors/search_error.py` |
| `ApiV3Search400ErrorSearch` | `shortcut_software/models/api_v3_search400_error_search.py` |

### client.search.search_documents

- **Route**: `GET /api/v3/search/documents`
- **Auth**: `api_token`
- **Signature**: `def search_documents(title: str, *, archived: bool | None = None, created_by_me: bool | None = None, followed_by_me: bool | None = None, page_size: int | None = None, next_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `title`
- **Params**: `title` — query · `archived` — query · `created_by_me` — query · `followed_by_me` — query · `page_size` — query · `next_` — query `next`
- **Returns (parsed)**: `ApiV3SearchDocumentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchDocumentsResponse, SearchDocumentsErrorBody]`
- **Error**: `SearchDocumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchDocuments400ErrorSearchDocuments` [400] · `DisabledFeatureError` [403] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3SearchDocumentsResponse` | `shortcut_software/models/api_v3_search_documents_response.py` |
| `SearchDocumentsErrorBody` | `shortcut_software/errors/search_documents_error.py` |
| `ApiV3SearchDocuments400ErrorSearchDocuments` | `shortcut_software/models/api_v3_search_documents400_error_search_documents.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.search.search_epics

- **Route**: `GET /api/v3/search/epics`
- **Auth**: `api_token`
- **Signature**: `def search_epics(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchEpicsResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchEpicsResponse, SearchEpicsErrorBody]`
- **Error**: `SearchEpicsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchEpics400ErrorSearchEpics` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchEpicsResponse` | `shortcut_software/models/api_v3_search_epics_response.py` |
| `SearchEpicsErrorBody` | `shortcut_software/errors/search_epics_error.py` |
| `ApiV3SearchEpics400ErrorSearchEpics` | `shortcut_software/models/api_v3_search_epics400_error_search_epics.py` |

### client.search.search_iterations

- **Route**: `GET /api/v3/search/iterations`
- **Auth**: `api_token`
- **Signature**: `def search_iterations(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchIterationsResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchIterationsResponse, SearchIterationsErrorBody]`
- **Error**: `SearchIterationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchIterations400ErrorSearchIterations` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchIterationsResponse` | `shortcut_software/models/api_v3_search_iterations_response.py` |
| `SearchIterationsErrorBody` | `shortcut_software/errors/search_iterations_error.py` |
| `ApiV3SearchIterations400ErrorSearchIterations` | `shortcut_software/models/api_v3_search_iterations400_error_search_iterations.py` |

### client.search.search_milestones

- **Route**: `GET /api/v3/search/milestones`
- **Auth**: `api_token`
- **Signature**: `def search_milestones(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchMilestonesResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchMilestonesResponse, SearchMilestonesErrorBody]`
- **Error**: `SearchMilestonesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchMilestones400ErrorSearchMilestones` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchMilestonesResponse` | `shortcut_software/models/api_v3_search_milestones_response.py` |
| `SearchMilestonesErrorBody` | `shortcut_software/errors/search_milestones_error.py` |
| `ApiV3SearchMilestones400ErrorSearchMilestones` | `shortcut_software/models/api_v3_search_milestones400_error_search_milestones.py` |

### client.search.search_objectives

- **Route**: `GET /api/v3/search/objectives`
- **Auth**: `api_token`
- **Signature**: `def search_objectives(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchObjectivesResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchObjectivesResponse, SearchObjectivesErrorBody]`
- **Error**: `SearchObjectivesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchObjectives400ErrorSearchObjectives` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchObjectivesResponse` | `shortcut_software/models/api_v3_search_objectives_response.py` |
| `SearchObjectivesErrorBody` | `shortcut_software/errors/search_objectives_error.py` |
| `ApiV3SearchObjectives400ErrorSearchObjectives` | `shortcut_software/models/api_v3_search_objectives400_error_search_objectives.py` |

### client.search.search_stories

- **Route**: `GET /api/v3/search/stories`
- **Auth**: `api_token`
- **Signature**: `def search_stories(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `page_size` — query · `detail` — query · `next_` — query `next` · `entity_types` — query
- **Returns (parsed)**: `ApiV3SearchStoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3SearchStoriesResponse, SearchStoriesErrorBody]`
- **Error**: `SearchStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiV3SearchStories400ErrorSearchStories` [400] · `RawError` [404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DetailVariantZatlyhOrStr` | `shortcut_software/models/enums/detail_variant_zatlyh.py` |
| `EntityTypeOrStr` | `shortcut_software/models/enums/entity_type.py` |
| `ApiV3SearchStoriesResponse` | `shortcut_software/models/api_v3_search_stories_response.py` |
| `SearchStoriesErrorBody` | `shortcut_software/errors/search_stories_error.py` |
| `ApiV3SearchStories400ErrorSearchStories` | `shortcut_software/models/api_v3_search_stories400_error_search_stories.py` |

