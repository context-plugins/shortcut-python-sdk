<!-- Generated file — do not edit; regenerated with the SDK. -->

# Documents — operations

Accessor: `client.documents` · Source: `shortcut_software/apis/documents.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.documents.create_doc

- **Route**: `POST /api/v3/documents`
- **Auth**: `api_token`
- **Signature**: `def create_doc(body: CreateDoc | CreateDocDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DocSlim`
- **Returns (raw)**: `ApiResult[DocSlim, CreateDocErrorBody]`
- **Error**: `CreateDocErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateDoc` | `shortcut_software/models/create_doc.py` |
| `CreateDocDict` | `shortcut_software/models/create_doc.py` |
| `DocSlim` | `shortcut_software/models/doc_slim.py` |
| `CreateDocErrorBody` | `shortcut_software/errors/create_doc_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.delete_doc

- **Route**: `DELETE /api/v3/documents/{doc-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_doc(doc_public_id: UUID, content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`, `content_type`
- **Params**: `doc_public_id` — path `doc-public-id` · `content_type` — header `Content-Type`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDocErrorBody]`
- **Error**: `DeleteDocErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `shortcut_software/models/enums/content_type.py` |
| `DeleteDocErrorBody` | `shortcut_software/errors/delete_doc_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.get_doc

- **Route**: `GET /api/v3/documents/{doc-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_doc(doc_public_id: UUID, *, content_format: ContentFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`
- **Params**: `doc_public_id` — path `doc-public-id` · `content_format` — query
- **Returns (parsed)**: `Doc`
- **Returns (raw)**: `ApiResult[Doc, GetDocErrorBody]`
- **Error**: `GetDocErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentFormatOrStr` | `shortcut_software/models/enums/content_format.py` |
| `Doc` | `shortcut_software/models/doc.py` |
| `GetDocErrorBody` | `shortcut_software/errors/get_doc_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.link_document_to_epic

- **Route**: `PUT /api/v3/documents/{doc-public-id}/epics/{epic-public-id}`
- **Auth**: `api_token`
- **Signature**: `def link_document_to_epic(doc_public_id: UUID, epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`, `epic_public_id`
- **Params**: `doc_public_id` — path `doc-public-id` · `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, LinkDocumentToEpicErrorBody]`
- **Error**: `LinkDocumentToEpicErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `UnprocessableError` [422] · `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `LinkDocumentToEpicErrorBody` | `shortcut_software/errors/link_document_to_epic_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |
| `UnprocessableError` | `shortcut_software/models/unprocessable_error.py` |

### client.documents.list_docs

- **Route**: `GET /api/v3/documents`
- **Auth**: `api_token`
- **Signature**: `def list_docs(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[DocSlim]`
- **Returns (raw)**: `ApiResult[list[DocSlim], ListDocsErrorBody]`
- **Error**: `ListDocsErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DocSlim` | `shortcut_software/models/doc_slim.py` |
| `ListDocsErrorBody` | `shortcut_software/errors/list_docs_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.list_document_epics

- **Route**: `GET /api/v3/documents/{doc-public-id}/epics`
- **Auth**: `api_token`
- **Signature**: `def list_document_epics(doc_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`
- **Params**: `doc_public_id` — path `doc-public-id`
- **Returns (parsed)**: `list[EpicSlim]`
- **Returns (raw)**: `ApiResult[list[EpicSlim], ListDocumentEpicsErrorBody]`
- **Error**: `ListDocumentEpicsErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `EpicSlim` | `shortcut_software/models/epic_slim.py` |
| `ListDocumentEpicsErrorBody` | `shortcut_software/errors/list_document_epics_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.unlink_document_from_epic

- **Route**: `DELETE /api/v3/documents/{doc-public-id}/epics/{epic-public-id}`
- **Auth**: `api_token`
- **Signature**: `def unlink_document_from_epic(doc_public_id: UUID, epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`, `epic_public_id`
- **Params**: `doc_public_id` — path `doc-public-id` · `epic_public_id` — path `epic-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnlinkDocumentFromEpicErrorBody]`
- **Error**: `UnlinkDocumentFromEpicErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UnlinkDocumentFromEpicErrorBody` | `shortcut_software/errors/unlink_document_from_epic_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

### client.documents.update_doc

- **Route**: `PUT /api/v3/documents/{doc-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_doc(doc_public_id: UUID, body: UpdateDoc | UpdateDocDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `doc_public_id`, `body`
- **Params**: `doc_public_id` — path `doc-public-id` · `body` — JSON body
- **Returns (parsed)**: `Doc`
- **Returns (raw)**: `ApiResult[Doc, UpdateDocErrorBody]`
- **Error**: `UpdateDocErrorBody` — **Case A (typed)**
- **Error arms**: `DisabledFeatureError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateDoc` | `shortcut_software/models/update_doc.py` |
| `UpdateDocDict` | `shortcut_software/models/update_doc.py` |
| `Doc` | `shortcut_software/models/doc.py` |
| `UpdateDocErrorBody` | `shortcut_software/errors/update_doc_error.py` |
| `DisabledFeatureError` | `shortcut_software/models/disabled_feature_error.py` |

