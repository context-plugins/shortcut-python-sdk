<!-- Generated file — do not edit; regenerated with the SDK. -->

# MilestonesApi — operations

Accessor: `client.milestones_api` · Source: `shortcut_software/apis/milestones_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.milestones_api.create_milestone

- **Route**: `POST /api/v3/milestones`
- **Auth**: `api_token`
- **Signature**: `def create_milestone(body: CreateMilestone | CreateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3MilestonesResponse`
- **Returns (raw)**: `ApiResult[ApiV3MilestonesResponse, CreateMilestoneErrorBody]`
- **Error**: `CreateMilestoneErrorBody` — **Case A (typed)**
- **Error arms**: `UnusableEntitlementError` [403] · `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateMilestone` | `shortcut_software/models/create_milestone.py` |
| `CreateMilestoneDict` | `shortcut_software/models/create_milestone.py` |
| `ApiV3MilestonesResponse` | `shortcut_software/models/api_v3_milestones_response.py` |
| `CreateMilestoneErrorBody` | `shortcut_software/errors/create_milestone_error.py` |
| `UnusableEntitlementError` | `shortcut_software/models/unusable_entitlement_error.py` |

### client.milestones_api.delete_milestone

- **Route**: `DELETE /api/v3/milestones/{milestone-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_milestone(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `milestone_public_id`
- **Params**: `milestone_public_id` — path `milestone-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMilestoneErrorBody]`
- **Error**: `DeleteMilestoneErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMilestoneErrorBody` | `shortcut_software/errors/delete_milestone_error.py` |

### client.milestones_api.get_milestone

- **Route**: `GET /api/v3/milestones/{milestone-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_milestone(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `milestone_public_id`
- **Params**: `milestone_public_id` — path `milestone-public-id`
- **Returns (parsed)**: `ApiV3MilestonesResponse`
- **Returns (raw)**: `ApiResult[ApiV3MilestonesResponse, GetMilestoneErrorBody]`
- **Error**: `GetMilestoneErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3MilestonesResponse` | `shortcut_software/models/api_v3_milestones_response.py` |
| `GetMilestoneErrorBody` | `shortcut_software/errors/get_milestone_error.py` |

### client.milestones_api.list_milestone_epics

- **Route**: `GET /api/v3/milestones/{milestone-public-id}/epics`
- **Auth**: `api_token`
- **Signature**: `def list_milestone_epics(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `milestone_public_id`
- **Params**: `milestone_public_id` — path `milestone-public-id`
- **Returns (parsed)**: `list[EpicSlim]`
- **Returns (raw)**: `ApiResult[list[EpicSlim], ListMilestoneEpicsErrorBody]`
- **Error**: `ListMilestoneEpicsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `EpicSlim` | `shortcut_software/models/epic_slim.py` |
| `ListMilestoneEpicsErrorBody` | `shortcut_software/errors/list_milestone_epics_error.py` |

### client.milestones_api.list_milestones

- **Route**: `GET /api/v3/milestones`
- **Auth**: `api_token`
- **Signature**: `def list_milestones(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Milestone]`
- **Returns (raw)**: `ApiResult[list[Milestone], ListMilestonesErrorBody]`
- **Error**: `ListMilestonesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `Milestone` | `shortcut_software/models/milestone.py` |
| `ListMilestonesErrorBody` | `shortcut_software/errors/list_milestones_error.py` |

### client.milestones_api.update_milestone

- **Route**: `PUT /api/v3/milestones/{milestone-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_milestone(milestone_public_id: int, body: UpdateMilestone | UpdateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `milestone_public_id`, `body`
- **Params**: `milestone_public_id` — path `milestone-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3MilestonesResponse`
- **Returns (raw)**: `ApiResult[ApiV3MilestonesResponse, UpdateMilestoneErrorBody]`
- **Error**: `UpdateMilestoneErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateMilestone` | `shortcut_software/models/update_milestone.py` |
| `UpdateMilestoneDict` | `shortcut_software/models/update_milestone.py` |
| `ApiV3MilestonesResponse` | `shortcut_software/models/api_v3_milestones_response.py` |
| `UpdateMilestoneErrorBody` | `shortcut_software/errors/update_milestone_error.py` |

