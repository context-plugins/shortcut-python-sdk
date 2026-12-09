<!-- Generated file — do not edit; regenerated with the SDK. -->

# StoriesApi — operations

Accessor: `client.stories_api` · Source: `shortcut_software/apis/stories_api.py` · 23 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stories_api.create_multiple_stories

- **Route**: `POST /api/v3/stories/bulk`
- **Auth**: `api_token`
- **Signature**: `def create_multiple_stories(body: CreateStories | CreateStoriesDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[StorySlim]`
- **Returns (raw)**: `ApiResult[list[StorySlim], CreateMultipleStoriesErrorBody]`
- **Error**: `CreateMultipleStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStories` | `shortcut_software/models/create_stories.py` |
| `CreateStoriesDict` | `shortcut_software/models/create_stories.py` |
| `StorySlim` | `shortcut_software/models/story_slim.py` |
| `CreateMultipleStoriesErrorBody` | `shortcut_software/errors/create_multiple_stories_error.py` |

### client.stories_api.create_story

- **Route**: `POST /api/v3/stories`
- **Auth**: `api_token`
- **Signature**: `def create_story(body: ApiV3StoriesRequest | ApiV3StoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesResponse, CreateStoryErrorBody]`
- **Error**: `CreateStoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesRequest` | `shortcut_software/models/api_v3_stories_request.py` |
| `ApiV3StoriesRequestDict` | `shortcut_software/models/api_v3_stories_request.py` |
| `ApiV3StoriesResponse` | `shortcut_software/models/api_v3_stories_response.py` |
| `CreateStoryErrorBody` | `shortcut_software/errors/create_story_error.py` |

### client.stories_api.create_story_comment

- **Route**: `POST /api/v3/stories/{story-public-id}/comments`
- **Auth**: `api_token`
- **Signature**: `def create_story_comment(story_public_id: int, body: CreateStoryComment | CreateStoryCommentDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesCommentsResponse, CreateStoryCommentErrorBody]`
- **Error**: `CreateStoryCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateStoryComment` | `shortcut_software/models/create_story_comment.py` |
| `CreateStoryCommentDict` | `shortcut_software/models/create_story_comment.py` |
| `ApiV3StoriesCommentsResponse` | `shortcut_software/models/api_v3_stories_comments_response.py` |
| `CreateStoryCommentErrorBody` | `shortcut_software/errors/create_story_comment_error.py` |

### client.stories_api.create_story_from_template

- **Route**: `POST /api/v3/stories/from-template`
- **Auth**: `api_token`
- **Signature**: `def create_story_from_template(body: ApiV3StoriesFromTemplateRequest | ApiV3StoriesFromTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesFromTemplateResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesFromTemplateResponse, CreateStoryFromTemplateErrorBody]`
- **Error**: `CreateStoryFromTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesFromTemplateRequest` | `shortcut_software/models/api_v3_stories_from_template_request.py` |
| `ApiV3StoriesFromTemplateRequestDict` | `shortcut_software/models/api_v3_stories_from_template_request.py` |
| `ApiV3StoriesFromTemplateResponse` | `shortcut_software/models/api_v3_stories_from_template_response.py` |
| `CreateStoryFromTemplateErrorBody` | `shortcut_software/errors/create_story_from_template_error.py` |

### client.stories_api.create_story_reaction

- **Route**: `POST /api/v3/stories/{story-public-id}/comments/{comment-public-id}/reactions`
- **Auth**: `api_token`
- **Signature**: `def create_story_reaction(story_public_id: int, comment_public_id: int, body: CreateOrDeleteStoryReaction | CreateOrDeleteStoryReactionDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id` · `body` — JSON body
- **Returns (parsed)**: `list[StoryReaction]`
- **Returns (raw)**: `ApiResult[list[StoryReaction], CreateStoryReactionErrorBody]`
- **Error**: `CreateStoryReactionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateOrDeleteStoryReaction` | `shortcut_software/models/create_or_delete_story_reaction.py` |
| `CreateOrDeleteStoryReactionDict` | `shortcut_software/models/create_or_delete_story_reaction.py` |
| `StoryReaction` | `shortcut_software/models/story_reaction.py` |
| `CreateStoryReactionErrorBody` | `shortcut_software/errors/create_story_reaction_error.py` |

### client.stories_api.create_task

- **Route**: `POST /api/v3/stories/{story-public-id}/tasks`
- **Auth**: `api_token`
- **Signature**: `def create_task(story_public_id: int, body: CreateTask | CreateTaskDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesTasksResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesTasksResponse, CreateTaskErrorBody]`
- **Error**: `CreateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `CreateTask` | `shortcut_software/models/create_task.py` |
| `CreateTaskDict` | `shortcut_software/models/create_task.py` |
| `ApiV3StoriesTasksResponse` | `shortcut_software/models/api_v3_stories_tasks_response.py` |
| `CreateTaskErrorBody` | `shortcut_software/errors/create_task_error.py` |

### client.stories_api.delete_multiple_stories

- **Route**: `DELETE /api/v3/stories/bulk`
- **Auth**: `api_token`
- **Signature**: `def delete_multiple_stories(content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `content_type`
- **Params**: `content_type` — header `Content-Type`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteMultipleStoriesErrorBody]`
- **Error**: `DeleteMultipleStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `shortcut_software/models/enums/content_type.py` |
| `DeleteMultipleStoriesErrorBody` | `shortcut_software/errors/delete_multiple_stories_error.py` |

### client.stories_api.delete_story

- **Route**: `DELETE /api/v3/stories/{story-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_story(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`
- **Params**: `story_public_id` — path `story-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStoryErrorBody]`
- **Error**: `DeleteStoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStoryErrorBody` | `shortcut_software/errors/delete_story_error.py` |

### client.stories_api.delete_story_comment

- **Route**: `DELETE /api/v3/stories/{story-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_story_comment(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStoryCommentErrorBody]`
- **Error**: `DeleteStoryCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStoryCommentErrorBody` | `shortcut_software/errors/delete_story_comment_error.py` |

### client.stories_api.delete_story_reaction

- **Route**: `DELETE /api/v3/stories/{story-public-id}/comments/{comment-public-id}/reactions`
- **Auth**: `api_token`
- **Signature**: `def delete_story_reaction(story_public_id: int, comment_public_id: int, content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`, `content_type`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id` · `content_type` — header `Content-Type`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStoryReactionErrorBody]`
- **Error**: `DeleteStoryReactionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ContentTypeOrStr` | `shortcut_software/models/enums/content_type.py` |
| `DeleteStoryReactionErrorBody` | `shortcut_software/errors/delete_story_reaction_error.py` |

### client.stories_api.delete_task

- **Route**: `DELETE /api/v3/stories/{story-public-id}/tasks/{task-public-id}`
- **Auth**: `api_token`
- **Signature**: `def delete_task(story_public_id: int, task_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `task_public_id`
- **Params**: `story_public_id` — path `story-public-id` · `task_public_id` — path `task-public-id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTaskErrorBody]`
- **Error**: `DeleteTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTaskErrorBody` | `shortcut_software/errors/delete_task_error.py` |

### client.stories_api.get_story

- **Route**: `GET /api/v3/stories/{story-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_story(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`
- **Params**: `story_public_id` — path `story-public-id`
- **Returns (parsed)**: `ApiV3StoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesResponse, GetStoryErrorBody]`
- **Error**: `GetStoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesResponse` | `shortcut_software/models/api_v3_stories_response.py` |
| `GetStoryErrorBody` | `shortcut_software/errors/get_story_error.py` |

### client.stories_api.get_story_comment

- **Route**: `GET /api/v3/stories/{story-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_story_comment(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id`
- **Returns (parsed)**: `ApiV3StoriesCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesCommentsResponse, GetStoryCommentErrorBody]`
- **Error**: `GetStoryCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesCommentsResponse` | `shortcut_software/models/api_v3_stories_comments_response.py` |
| `GetStoryCommentErrorBody` | `shortcut_software/errors/get_story_comment_error.py` |

### client.stories_api.get_task

- **Route**: `GET /api/v3/stories/{story-public-id}/tasks/{task-public-id}`
- **Auth**: `api_token`
- **Signature**: `def get_task(story_public_id: int, task_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `task_public_id`
- **Params**: `story_public_id` — path `story-public-id` · `task_public_id` — path `task-public-id`
- **Returns (parsed)**: `ApiV3StoriesTasksResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesTasksResponse, GetTaskErrorBody]`
- **Error**: `GetTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesTasksResponse` | `shortcut_software/models/api_v3_stories_tasks_response.py` |
| `GetTaskErrorBody` | `shortcut_software/errors/get_task_error.py` |

### client.stories_api.list_story_comment

- **Route**: `GET /api/v3/stories/{story-public-id}/comments`
- **Auth**: `api_token`
- **Signature**: `def list_story_comment(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`
- **Params**: `story_public_id` — path `story-public-id`
- **Returns (parsed)**: `list[StoryComment]`
- **Returns (raw)**: `ApiResult[list[StoryComment], ListStoryCommentErrorBody]`
- **Error**: `ListStoryCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `StoryComment` | `shortcut_software/models/story_comment.py` |
| `ListStoryCommentErrorBody` | `shortcut_software/errors/list_story_comment_error.py` |

### client.stories_api.list_story_sub_tasks

- **Route**: `GET /api/v3/stories/{story-public-id}/sub-tasks`
- **Auth**: `api_token`
- **Signature**: `def list_story_sub_tasks(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`
- **Params**: `story_public_id` — path `story-public-id`
- **Returns (parsed)**: `list[StorySlim]`
- **Returns (raw)**: `ApiResult[list[StorySlim], ListStorySubTasksErrorBody]`
- **Error**: `ListStorySubTasksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `StorySlim` | `shortcut_software/models/story_slim.py` |
| `ListStorySubTasksErrorBody` | `shortcut_software/errors/list_story_sub_tasks_error.py` |

### client.stories_api.query_stories

- **Route**: `POST /api/v3/stories/search`
- **Auth**: `api_token`
- **Signature**: `def query_stories(body: SearchStories | SearchStoriesDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[StorySlim]`
- **Returns (raw)**: `ApiResult[list[StorySlim], QueryStoriesErrorBody]`
- **Error**: `QueryStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `SearchStories` | `shortcut_software/models/search_stories.py` |
| `SearchStoriesDict` | `shortcut_software/models/search_stories.py` |
| `StorySlim` | `shortcut_software/models/story_slim.py` |
| `QueryStoriesErrorBody` | `shortcut_software/errors/query_stories_error.py` |

### client.stories_api.story_history

- **Route**: `GET /api/v3/stories/{story-public-id}/history`
- **Auth**: `api_token`
- **Signature**: `def story_history(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`
- **Params**: `story_public_id` — path `story-public-id`
- **Returns (parsed)**: `list[History]`
- **Returns (raw)**: `ApiResult[list[History], StoryHistoryErrorBody]`
- **Error**: `StoryHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `History` | `shortcut_software/models/history.py` |
| `StoryHistoryErrorBody` | `shortcut_software/errors/story_history_error.py` |

### client.stories_api.unlink_comment_thread_from_slack

- **Route**: `POST /api/v3/stories/{story-public-id}/comments/{comment-public-id}/unlink-from-slack`
- **Auth**: `api_token`
- **Signature**: `def unlink_comment_thread_from_slack(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id`
- **Returns (parsed)**: `ApiV3StoriesCommentsUnlinkFromSlackResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesCommentsUnlinkFromSlackResponse, UnlinkCommentThreadFromSlackErrorBody]`
- **Error**: `UnlinkCommentThreadFromSlackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV3StoriesCommentsUnlinkFromSlackResponse` | `shortcut_software/models/api_v3_stories_comments_unlink_from_slack_response.py` |
| `UnlinkCommentThreadFromSlackErrorBody` | `shortcut_software/errors/unlink_comment_thread_from_slack_error.py` |

### client.stories_api.update_multiple_stories

- **Route**: `PUT /api/v3/stories/bulk`
- **Auth**: `api_token`
- **Signature**: `def update_multiple_stories(body: UpdateStories | UpdateStoriesDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[StorySlim]`
- **Returns (raw)**: `ApiResult[list[StorySlim], UpdateMultipleStoriesErrorBody]`
- **Error**: `UpdateMultipleStoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStories` | `shortcut_software/models/update_stories.py` |
| `UpdateStoriesDict` | `shortcut_software/models/update_stories.py` |
| `StorySlim` | `shortcut_software/models/story_slim.py` |
| `UpdateMultipleStoriesErrorBody` | `shortcut_software/errors/update_multiple_stories_error.py` |

### client.stories_api.update_story

- **Route**: `PUT /api/v3/stories/{story-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_story(story_public_id: int, body: UpdateStory | UpdateStoryDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesResponse, UpdateStoryErrorBody]`
- **Error**: `UpdateStoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStory` | `shortcut_software/models/update_story.py` |
| `UpdateStoryDict` | `shortcut_software/models/update_story.py` |
| `ApiV3StoriesResponse` | `shortcut_software/models/api_v3_stories_response.py` |
| `UpdateStoryErrorBody` | `shortcut_software/errors/update_story_error.py` |

### client.stories_api.update_story_comment

- **Route**: `PUT /api/v3/stories/{story-public-id}/comments/{comment-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_story_comment(story_public_id: int, comment_public_id: int, body: UpdateStoryComment | UpdateStoryCommentDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `comment_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `comment_public_id` — path `comment-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesCommentsResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesCommentsResponse, UpdateStoryCommentErrorBody]`
- **Error**: `UpdateStoryCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateStoryComment` | `shortcut_software/models/update_story_comment.py` |
| `UpdateStoryCommentDict` | `shortcut_software/models/update_story_comment.py` |
| `ApiV3StoriesCommentsResponse` | `shortcut_software/models/api_v3_stories_comments_response.py` |
| `UpdateStoryCommentErrorBody` | `shortcut_software/errors/update_story_comment_error.py` |

### client.stories_api.update_task

- **Route**: `PUT /api/v3/stories/{story-public-id}/tasks/{task-public-id}`
- **Auth**: `api_token`
- **Signature**: `def update_task(story_public_id: int, task_public_id: int, body: UpdateTask | UpdateTaskDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `story_public_id`, `task_public_id`, `body`
- **Params**: `story_public_id` — path `story-public-id` · `task_public_id` — path `task-public-id` · `body` — JSON body
- **Returns (parsed)**: `ApiV3StoriesTasksResponse`
- **Returns (raw)**: `ApiResult[ApiV3StoriesTasksResponse, UpdateTaskErrorBody]`
- **Error**: `UpdateTaskErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 422, anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateTask` | `shortcut_software/models/update_task.py` |
| `UpdateTaskDict` | `shortcut_software/models/update_task.py` |
| `ApiV3StoriesTasksResponse` | `shortcut_software/models/api_v3_stories_tasks_response.py` |
| `UpdateTaskErrorBody` | `shortcut_software/errors/update_task_error.py` |

