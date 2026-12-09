# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [ShortcutSoftwareClient](shortcut_software/client.py)

## Categories

> Source: [Categories](shortcut_software/apis/categories.py)

<details>
<summary><code>def create_category(body: CreateCategory | CreateCategoryDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3CategoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Category allows you to create a new Category in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.create_category(CreateCategory(name="some example string"))
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCategoryErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.create_category(CreateCategory(name="some example string"))
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCategoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateCategory](shortcut_software/models/create_category.py) \| [CreateCategoryDict](shortcut_software/models/create_category.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3CategoriesResponse](shortcut_software/models/api_v3_categories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateCategoryErrorBody](shortcut_software/errors/create_category_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_category(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Category can be used to delete any Category.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.categories.delete_category(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCategoryErrorBody
```

**Async**

```python
try:
    await async_client.categories.delete_category(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCategoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category_public_id</code> | <code>int</code> | The unique ID of the Category. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteCategoryErrorBody](shortcut_software/errors/delete_category_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_category(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3CategoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Category returns information about the selected Category.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.get_category(1)
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCategoryErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.get_category(1)
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCategoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category_public_id</code> | <code>int</code> | The unique ID of the Category. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3CategoriesResponse](shortcut_software/models/api_v3_categories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetCategoryErrorBody](shortcut_software/errors/get_category_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_categories(*, request_options: RequestOptionsOrDict | None = None) -> list[Category]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Categories returns a list of all Categories and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.list_categories()
    # TODO: Handle 'response' of type list[Category]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.list_categories()
    # TODO: Handle 'response' of type list[Category]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Category](shortcut_software/models/category.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListCategoriesErrorBody](shortcut_software/errors/list_categories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_category_milestones(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[Milestone]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Category Milestones returns a list of all Milestones with the Category.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.list_category_milestones(1)
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoryMilestonesErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.list_category_milestones(1)
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoryMilestonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category_public_id</code> | <code>int</code> | The unique ID of the Category. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Milestone](shortcut_software/models/milestone.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListCategoryMilestonesErrorBody](shortcut_software/errors/list_category_milestones_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_category_objectives(category_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[Milestone]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all Objectives with the Category.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.list_category_objectives(1)
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoryObjectivesErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.list_category_objectives(1)
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCategoryObjectivesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category_public_id</code> | <code>int</code> | The unique ID of the Category. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Milestone](shortcut_software/models/milestone.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListCategoryObjectivesErrorBody](shortcut_software/errors/list_category_objectives_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_category(category_public_id: int, body: UpdateCategory | UpdateCategoryDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3CategoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Category allows you to replace a Category name with another name. If you try to name a Category something that already exists, you will receive a 422 response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.categories.update_category(1, UpdateCategory())
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCategoryErrorBody
```

**Async**

```python
try:
    response = await async_client.categories.update_category(1, UpdateCategory())
    # TODO: Handle 'response' of type ApiV3CategoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCategoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category_public_id</code> | <code>int</code> | The unique ID of the Category you wish to update. |
| <code>body</code> | <code>[UpdateCategory](shortcut_software/models/update_category.py) \| [UpdateCategoryDict](shortcut_software/models/update_category.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3CategoriesResponse](shortcut_software/models/api_v3_categories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateCategoryErrorBody](shortcut_software/errors/update_category_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomFields

> Source: [CustomFields](shortcut_software/apis/custom_fields.py)

<details>
<summary><code>def delete_custom_field(custom_field_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.custom_fields.delete_custom_field(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomFieldErrorBody
```

**Async**

```python
try:
    await async_client.custom_fields.delete_custom_field(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>custom_field_public_id</code> | <code>UUID</code> | The unique ID of the CustomField. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteCustomFieldErrorBody](shortcut_software/errors/delete_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_field(custom_field_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> CustomField</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_fields.get_custom_field(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type CustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_fields.get_custom_field(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type CustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>custom_field_public_id</code> | <code>UUID</code> | The unique ID of the CustomField. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomField](shortcut_software/models/custom_field.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetCustomFieldErrorBody](shortcut_software/errors/get_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_custom_fields(*, request_options: RequestOptionsOrDict | None = None) -> list[CustomField]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_fields.list_custom_fields()
    # TODO: Handle 'response' of type list[CustomField]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomFieldsErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_fields.list_custom_fields()
    # TODO: Handle 'response' of type list[CustomField]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[CustomField](shortcut_software/models/custom_field.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListCustomFieldsErrorBody](shortcut_software/errors/list_custom_fields_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_custom_field(custom_field_public_id: UUID, body: UpdateCustomField | UpdateCustomFieldDict, *, request_options: RequestOptionsOrDict | None = None) -> CustomField</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Custom Field can be used to update the definition of a Custom Field. The order of items in the 'values' collection is interpreted to be their ascending sort order.To delete an existing enum value, simply omit it from the 'values' collection. New enum values may be created inline by including an object in the 'values' collection having a 'value' entry with no 'id' (eg. {'value': 'myNewValue', 'color_key': 'green'}).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.custom_fields.update_custom_field(
        UUID("00000000-0000-0000-0000-000000000000"), UpdateCustomField()
    )
    # TODO: Handle 'response' of type CustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCustomFieldErrorBody
```

**Async**

```python
try:
    response = await async_client.custom_fields.update_custom_field(
        UUID("00000000-0000-0000-0000-000000000000"), UpdateCustomField()
    )
    # TODO: Handle 'response' of type CustomField
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCustomFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>custom_field_public_id</code> | <code>UUID</code> | The unique ID of the CustomField. |
| <code>body</code> | <code>[UpdateCustomField](shortcut_software/models/update_custom_field.py) \| [UpdateCustomFieldDict](shortcut_software/models/update_custom_field.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CustomField](shortcut_software/models/custom_field.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateCustomFieldErrorBody](shortcut_software/errors/update_custom_field_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 409 | <code>[ApiV3CustomFields409ErrorUpdateCustomField](shortcut_software/models/api_v3_custom_fields409_error_update_custom_field.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Documents

> Source: [Documents](shortcut_software/apis/documents.py)

<details>
<summary><code>def create_doc(body: CreateDoc | CreateDocDict, *, request_options: RequestOptionsOrDict | None = None) -> DocSlim</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Doc. Supports markdown or HTML input via content_format parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.documents.create_doc(CreateDoc(title="some example string", content="some example string"))
    # TODO: Handle 'response' of type DocSlim
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDocErrorBody
```

**Async**

```python
try:
    response = await async_client.documents.create_doc(
        CreateDoc(title="some example string", content="some example string")
    )
    # TODO: Handle 'response' of type DocSlim
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateDocErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateDoc](shortcut_software/models/create_doc.py) \| [CreateDocDict](shortcut_software/models/create_doc.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DocSlim](shortcut_software/models/doc_slim.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateDocErrorBody](shortcut_software/errors/create_doc_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_doc(doc_public_id: UUID, content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently deletes a Doc and its associated data. Requires admin access to the doc. When a document is deleted, connected clients will be notified via SSE events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.documents.delete_doc(UUID("00000000-0000-0000-0000-000000000000"), ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDocErrorBody
```

**Async**

```python
try:
    await async_client.documents.delete_doc(UUID("00000000-0000-0000-0000-000000000000"), ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteDocErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The Doc's public ID |
| <code>content_type</code> | <code>[ContentTypeOrStr](shortcut_software/models/enums/content_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteDocErrorBody](shortcut_software/errors/delete_doc_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_doc(doc_public_id: UUID, *, content_format: ContentFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> Doc</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Doc by its public ID with content. Use content_format=html query parameter to include HTML content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.documents.get_doc(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type Doc
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDocErrorBody
```

**Async**

```python
try:
    response = await async_client.documents.get_doc(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type Doc
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDocErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The Doc's public ID |
| <code>content_format</code> | <code>[ContentFormatOrStr](shortcut_software/models/enums/content_format.py) \| None</code> | Format of the content to return. Defaults to 'markdown'. If 'html', includes HTML content in response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Doc](shortcut_software/models/doc.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetDocErrorBody](shortcut_software/errors/get_doc_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def link_document_to_epic(doc_public_id: UUID, epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a relationship between a Document and an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.documents.link_document_to_epic(UUID("00000000-0000-0000-0000-000000000000"), 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LinkDocumentToEpicErrorBody
```

**Async**

```python
try:
    await async_client.documents.link_document_to_epic(UUID("00000000-0000-0000-0000-000000000000"), 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LinkDocumentToEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The public ID of the Document. |
| <code>epic_public_id</code> | <code>int</code> | The public ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[LinkDocumentToEpicErrorBody](shortcut_software/errors/link_document_to_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| 422 | <code>[UnprocessableError](shortcut_software/models/unprocessable_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_docs(*, request_options: RequestOptionsOrDict | None = None) -> list[DocSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Docs returns a list of Doc that the current user can read.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.documents.list_docs()
    # TODO: Handle 'response' of type list[DocSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDocsErrorBody
```

**Async**

```python
try:
    response = await async_client.documents.list_docs()
    # TODO: Handle 'response' of type list[DocSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDocsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[DocSlim](shortcut_software/models/doc_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListDocsErrorBody](shortcut_software/errors/list_docs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_document_epics(doc_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> list[EpicSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all Epics related to this Document.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.documents.list_document_epics(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDocumentEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.documents.list_document_epics(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDocumentEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The public ID of the Document. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EpicSlim](shortcut_software/models/epic_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListDocumentEpicsErrorBody](shortcut_software/errors/list_document_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_document_from_epic(doc_public_id: UUID, epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a relationship between a Document and an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.documents.unlink_document_from_epic(UUID("00000000-0000-0000-0000-000000000000"), 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnlinkDocumentFromEpicErrorBody
```

**Async**

```python
try:
    await async_client.documents.unlink_document_from_epic(UUID("00000000-0000-0000-0000-000000000000"), 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnlinkDocumentFromEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The public ID of the Document. |
| <code>epic_public_id</code> | <code>int</code> | The public ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UnlinkDocumentFromEpicErrorBody](shortcut_software/errors/unlink_document_from_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_doc(doc_public_id: UUID, body: UpdateDoc | UpdateDocDict, *, request_options: RequestOptionsOrDict | None = None) -> Doc</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing Doc's title and/or content. Supports markdown or HTML input via content_format parameter. When a document is updated: (1) For Tiptap-migrated docs, SSE events notify connected Tiptap clients to refresh. (2) For non-migrated docs, CKEditor cache is flushed and SSE events notify connected CKEditor users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.documents.update_doc(UUID("00000000-0000-0000-0000-000000000000"), UpdateDoc())
    # TODO: Handle 'response' of type Doc
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDocErrorBody
```

**Async**

```python
try:
    response = await async_client.documents.update_doc(UUID("00000000-0000-0000-0000-000000000000"), UpdateDoc())
    # TODO: Handle 'response' of type Doc
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDocErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>doc_public_id</code> | <code>UUID</code> | The Doc's public ID |
| <code>body</code> | <code>[UpdateDoc](shortcut_software/models/update_doc.py) \| [UpdateDocDict](shortcut_software/models/update_doc.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Doc](shortcut_software/models/doc.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateDocErrorBody](shortcut_software/errors/update_doc_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EntityTemplates

> Source: [EntityTemplates](shortcut_software/apis/entity_templates.py)

<details>
<summary><code>def create_entity_template(body: ApiV3EntityTemplatesRequest | ApiV3EntityTemplatesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EntityTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new entity template for the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.entity_templates.create_entity_template(
        ApiV3EntityTemplatesRequest(
            name="some example string", story_contents=StoryContentsWithFileIdsWithNonNullableProjectId()
        ),
    )
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEntityTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.entity_templates.create_entity_template(
        ApiV3EntityTemplatesRequest(
            name="some example string", story_contents=StoryContentsWithFileIdsWithNonNullableProjectId()
        ),
    )
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEntityTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV3EntityTemplatesRequest](shortcut_software/models/api_v3_entity_templates_request.py) \| [ApiV3EntityTemplatesRequestDict](shortcut_software/models/api_v3_entity_templates_request.py)</code> | Request parameters for creating an entirely new entity template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EntityTemplatesResponse](shortcut_software/models/api_v3_entity_templates_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateEntityTemplateErrorBody](shortcut_software/errors/create_entity_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_entity_template(entity_template_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.entity_templates.delete_entity_template(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEntityTemplateErrorBody
```

**Async**

```python
try:
    await async_client.entity_templates.delete_entity_template(UUID("00000000-0000-0000-0000-000000000000"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEntityTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>entity_template_public_id</code> | <code>UUID</code> | The unique ID of the entity template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteEntityTemplateErrorBody](shortcut_software/errors/delete_entity_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_story_templates(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the Story Template feature for the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.entity_templates.disable_story_templates()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableStoryTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.entity_templates.disable_story_templates()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableStoryTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DisableStoryTemplatesErrorBody](shortcut_software/errors/disable_story_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_story_templates(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the Story Template feature for the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.entity_templates.enable_story_templates()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableStoryTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.entity_templates.enable_story_templates()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableStoryTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[EnableStoryTemplatesErrorBody](shortcut_software/errors/enable_story_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_entity_template(entity_template_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EntityTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Entity Template returns information about a given entity template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.entity_templates.get_entity_template(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEntityTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.entity_templates.get_entity_template(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEntityTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>entity_template_public_id</code> | <code>UUID</code> | The unique ID of the entity template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EntityTemplatesResponse](shortcut_software/models/api_v3_entity_templates_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetEntityTemplateErrorBody](shortcut_software/errors/get_entity_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_templates(*, request_options: RequestOptionsOrDict | None = None) -> list[EntityTemplate]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all the entity templates for the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.entity_templates.list_entity_templates()
    # TODO: Handle 'response' of type list[EntityTemplate]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEntityTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.entity_templates.list_entity_templates()
    # TODO: Handle 'response' of type list[EntityTemplate]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEntityTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EntityTemplate](shortcut_software/models/entity_template.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEntityTemplatesErrorBody](shortcut_software/errors/list_entity_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_entity_template(entity_template_public_id: UUID, body: ApiV3EntityTemplatesRequestUpdateEntityTemplate | ApiV3EntityTemplatesRequestUpdateEntityTemplateDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EntityTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an entity template's name or its contents.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.entity_templates.update_entity_template(
        UUID("00000000-0000-0000-0000-000000000000"), ApiV3EntityTemplatesRequestUpdateEntityTemplate()
    )
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEntityTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.entity_templates.update_entity_template(
        UUID("00000000-0000-0000-0000-000000000000"), ApiV3EntityTemplatesRequestUpdateEntityTemplate()
    )
    # TODO: Handle 'response' of type ApiV3EntityTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEntityTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>entity_template_public_id</code> | <code>UUID</code> | The unique ID of the template to be updated. |
| <code>body</code> | <code>[ApiV3EntityTemplatesRequestUpdateEntityTemplate](shortcut_software/models/api_v3_entity_templates_request_update_entity_template.py) \| [ApiV3EntityTemplatesRequestUpdateEntityTemplateDict](shortcut_software/models/api_v3_entity_templates_request_update_entity_template.py)</code> | Request parameters for changing either a template's name or any of<br>  the attributes it is designed to pre-populate. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EntityTemplatesResponse](shortcut_software/models/api_v3_entity_templates_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateEntityTemplateErrorBody](shortcut_software/errors/update_entity_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EpicWorkflowApi

> Source: [EpicWorkflowApi](shortcut_software/apis/epic_workflow_api.py)

<details>
<summary><code>def get_epic_workflow(*, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicWorkflowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Epic Workflow for the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epic_workflow_api.get_epic_workflow()
    # TODO: Handle 'response' of type ApiV3EpicWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.epic_workflow_api.get_epic_workflow()
    # TODO: Handle 'response' of type ApiV3EpicWorkflowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicWorkflowResponse](shortcut_software/models/api_v3_epic_workflow_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetEpicWorkflowErrorBody](shortcut_software/errors/get_epic_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EpicsApi

> Source: [EpicsApi](shortcut_software/apis/epics_api.py)

<details>
<summary><code>def create_epic(body: CreateEpic | CreateEpicDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Epic allows you to create a new Epic in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.create_epic(CreateEpic(name="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.create_epic(CreateEpic(name="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateEpic](shortcut_software/models/create_epic.py) \| [CreateEpicDict](shortcut_software/models/create_epic.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsResponse](shortcut_software/models/api_v3_epics_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateEpicErrorBody](shortcut_software/errors/create_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_epic_comment(epic_public_id: int, body: CreateEpicComment | CreateEpicCommentDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This endpoint allows you to create a threaded Comment on an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.create_epic_comment(1, CreateEpicComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.create_epic_comment(1, CreateEpicComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The ID of the associated Epic. |
| <code>body</code> | <code>[CreateEpicComment](shortcut_software/models/create_epic_comment.py) \| [CreateEpicCommentDict](shortcut_software/models/create_epic_comment.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsCommentsResponse](shortcut_software/models/api_v3_epics_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateEpicCommentErrorBody](shortcut_software/errors/create_epic_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_epic_comment_comment(epic_public_id: int, comment_public_id: int, body: CreateCommentComment | CreateCommentCommentDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This endpoint allows you to create a nested Comment reply to an existing Epic Comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.create_epic_comment_comment(1, 1, CreateCommentComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicCommentCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.create_epic_comment_comment(
        1, 1, CreateCommentComment(text="some example string")
    )
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicCommentCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The ID of the associated Epic. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the parent Epic Comment. |
| <code>body</code> | <code>[CreateCommentComment](shortcut_software/models/create_comment_comment.py) \| [CreateCommentCommentDict](shortcut_software/models/create_comment_comment.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsCommentsResponse](shortcut_software/models/api_v3_epics_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateEpicCommentCommentErrorBody](shortcut_software/errors/create_epic_comment_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_epic_health(epic_public_id: int, body: CreateEpicHealth | CreateEpicHealthDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsHealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new health status for the specified Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.create_epic_health(1, CreateEpicHealth(status=Status1.AT_RISK))
    # TODO: Handle 'response' of type ApiV3EpicsHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.create_epic_health(1, CreateEpicHealth(status=Status1.AT_RISK))
    # TODO: Handle 'response' of type ApiV3EpicsHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateEpicHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>body</code> | <code>[CreateEpicHealth](shortcut_software/models/create_epic_health.py) \| [CreateEpicHealthDict](shortcut_software/models/create_epic_health.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsHealthResponse](shortcut_software/models/api_v3_epics_health_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateEpicHealthErrorBody](shortcut_software/errors/create_epic_health_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_epic(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Epic can be used to delete the Epic. The only required parameter is Epic ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.epics_api.delete_epic(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEpicErrorBody
```

**Async**

```python
try:
    await async_client.epics_api.delete_epic(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteEpicErrorBody](shortcut_software/errors/delete_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_epic_comment(epic_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This endpoint allows you to delete a Comment from an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.epics_api.delete_epic_comment(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEpicCommentErrorBody
```

**Async**

```python
try:
    await async_client.epics_api.delete_epic_comment(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteEpicCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The ID of the associated Epic. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteEpicCommentErrorBody](shortcut_software/errors/delete_epic_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_epic(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Epic returns information about the selected Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.get_epic(1)
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.get_epic(1)
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsResponse](shortcut_software/models/api_v3_epics_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetEpicErrorBody](shortcut_software/errors/get_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_epic_comment(epic_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This endpoint returns information about the selected Epic Comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.get_epic_comment(1, 1)
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.get_epic_comment(1, 1)
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The ID of the associated Epic. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsCommentsResponse](shortcut_software/models/api_v3_epics_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetEpicCommentErrorBody](shortcut_software/errors/get_epic_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_epic_health(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsHealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the current health for the specified Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.get_epic_health(1)
    # TODO: Handle 'response' of type ApiV3EpicsHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.get_epic_health(1)
    # TODO: Handle 'response' of type ApiV3EpicsHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetEpicHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsHealthResponse](shortcut_software/models/api_v3_epics_health_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetEpicHealthErrorBody](shortcut_software/errors/get_epic_health_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epic_comments(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[ThreadedComment]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all Comments on an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epic_comments(1)
    # TODO: Handle 'response' of type list[ThreadedComment]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicCommentsErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epic_comments(1)
    # TODO: Handle 'response' of type list[ThreadedComment]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicCommentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[ThreadedComment](shortcut_software/models/threaded_comment.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicCommentsErrorBody](shortcut_software/errors/list_epic_comments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epic_documents(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[DocSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all Documents related to this Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epic_documents(1)
    # TODO: Handle 'response' of type list[DocSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicDocumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epic_documents(1)
    # TODO: Handle 'response' of type list[DocSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicDocumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[DocSlim](shortcut_software/models/doc_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicDocumentsErrorBody](shortcut_software/errors/list_epic_documents_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epic_healths(epic_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[Health]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the history of health statuses for the specified Epic, most recent first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epic_healths(1)
    # TODO: Handle 'response' of type list[Health]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicHealthsErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epic_healths(1)
    # TODO: Handle 'response' of type list[Health]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicHealthsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Health](shortcut_software/models/health.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicHealthsErrorBody](shortcut_software/errors/list_epic_healths_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epic_stories(epic_public_id: int, *, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all Stories in an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epic_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epic_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Stories with their descriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicStoriesErrorBody](shortcut_software/errors/list_epic_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epics(*, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[EpicSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Epics returns a list of all Epics and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epics()
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epics()
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Epics with their descriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EpicSlim](shortcut_software/models/epic_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicsErrorBody](shortcut_software/errors/list_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_epics_paginated(*, includes_description: bool | None = None, page: int | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsPaginatedResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Epics with pagination returns a paginated list of Epics and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.list_epics_paginated()
    # TODO: Handle 'response' of type ApiV3EpicsPaginatedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicsPaginatedErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.list_epics_paginated()
    # TODO: Handle 'response' of type ApiV3EpicsPaginatedResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEpicsPaginatedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Epics with their descriptions.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | The page number to return, starting with 1. Defaults to 1.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of Epics to return per page. Minimum 1, maximum 250, default 10.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsPaginatedResponse](shortcut_software/models/api_v3_epics_paginated_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListEpicsPaginatedErrorBody](shortcut_software/errors/list_epics_paginated_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_epic(epic_public_id: int, body: UpdateEpic | UpdateEpicDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Epic can be used to update numerous fields in the Epic. The only required parameter is Epic ID, which can be found in the Shortcut UI.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.update_epic(1, UpdateEpic())
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEpicErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.update_epic(1, UpdateEpic())
    # TODO: Handle 'response' of type ApiV3EpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEpicErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The unique ID of the Epic. |
| <code>body</code> | <code>[UpdateEpic](shortcut_software/models/update_epic.py) \| [UpdateEpicDict](shortcut_software/models/update_epic.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsResponse](shortcut_software/models/api_v3_epics_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateEpicErrorBody](shortcut_software/errors/update_epic_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_epic_comment(epic_public_id: int, comment_public_id: int, body: UpdateComment | UpdateCommentDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3EpicsCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This endpoint allows you to update a threaded Comment on an Epic.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.epics_api.update_epic_comment(1, 1, UpdateComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEpicCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.epics_api.update_epic_comment(1, 1, UpdateComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3EpicsCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateEpicCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>epic_public_id</code> | <code>int</code> | The ID of the associated Epic. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>body</code> | <code>[UpdateComment](shortcut_software/models/update_comment.py) \| [UpdateCommentDict](shortcut_software/models/update_comment.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3EpicsCommentsResponse](shortcut_software/models/api_v3_epics_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateEpicCommentErrorBody](shortcut_software/errors/update_epic_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ExternalLink

> Source: [ExternalLink](shortcut_software/apis/external_link.py)

<details>
<summary><code>def get_external_link_stories(external_link: str, *, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Stories which have a given External Link associated with them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.external_link.get_external_link_stories("some example string")
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExternalLinkStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.external_link.get_external_link_stories("some example string")
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExternalLinkStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>external_link</code> | <code>str</code> | The external link associated with one or more stories. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetExternalLinkStoriesErrorBody](shortcut_software/errors/get_external_link_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Files

> Source: [Files](shortcut_software/apis/files.py)

<details>
<summary><code>def delete_file(file_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete File deletes a previously uploaded file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.files.delete_file(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFileErrorBody
```

**Async**

```python
try:
    await async_client.files.delete_file(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_public_id</code> | <code>int</code> | The File’s unique ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteFileErrorBody](shortcut_software/errors/delete_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_file(file_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3FilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get File returns information about the selected UploadedFile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.files.get_file(1)
    # TODO: Handle 'response' of type ApiV3FilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFileErrorBody
```

**Async**

```python
try:
    response = await async_client.files.get_file(1)
    # TODO: Handle 'response' of type ApiV3FilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_public_id</code> | <code>int</code> | The File’s unique ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3FilesResponse](shortcut_software/models/api_v3_files_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetFileErrorBody](shortcut_software/errors/get_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_files(*, request_options: RequestOptionsOrDict | None = None) -> list[UploadedFile]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Files returns a list of all UploadedFiles in the workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.files.list_files()
    # TODO: Handle 'response' of type list[UploadedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFilesErrorBody
```

**Async**

```python
try:
    response = await async_client.files.list_files()
    # TODO: Handle 'response' of type list[UploadedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[UploadedFile](shortcut_software/models/uploaded_file.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListFilesErrorBody](shortcut_software/errors/list_files_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_file(file_public_id: int, body: UpdateFile | UpdateFileDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3FilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update File updates the properties of an UploadedFile (but not its content).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.files.update_file(1, UpdateFile())
    # TODO: Handle 'response' of type ApiV3FilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFileErrorBody
```

**Async**

```python
try:
    response = await async_client.files.update_file(1, UpdateFile())
    # TODO: Handle 'response' of type ApiV3FilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file_public_id</code> | <code>int</code> | The unique ID assigned to the file in Shortcut. |
| <code>body</code> | <code>[UpdateFile](shortcut_software/models/update_file.py) \| [UpdateFileDict](shortcut_software/models/update_file.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3FilesResponse](shortcut_software/models/api_v3_files_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateFileErrorBody](shortcut_software/errors/update_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_files(file0: FileInput, *, story_id: int | None = None, file1: FileInput | None = None, file2: FileInput | None = None, file3: FileInput | None = None, request_options: RequestOptionsOrDict | None = None) -> list[UploadedFile]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Upload Files uploads one or many files and optionally associates them with a story.
Use the multipart/form-data content-type to upload.
Each `file` key should contain a separate file.
Each UploadedFile's name comes from the Content-Disposition header "filename" directive for that field.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.files.upload_files(Path("path/to/file.bin"))
    # TODO: Handle 'response' of type list[UploadedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UploadFilesErrorBody
```

**Async**

```python
try:
    response = await async_client.files.upload_files(Path("path/to/file.bin"))
    # TODO: Handle 'response' of type list[UploadedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UploadFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>file0</code> | <code>FileInput</code> | A file upload. At least one is required. |
| <code>story_id</code> | <code>int \| None</code> | The story ID that these files will be associated with.<br>**Default**: <code>None</code> |
| <code>file1</code> | <code>FileInput \| None</code> | Optional additional files.<br>**Default**: <code>None</code> |
| <code>file2</code> | <code>FileInput \| None</code> | Optional additional files.<br>**Default**: <code>None</code> |
| <code>file3</code> | <code>FileInput \| None</code> | Optional additional files.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[UploadedFile](shortcut_software/models/uploaded_file.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UploadFilesErrorBody](shortcut_software/errors/upload_files_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Groups

> Source: [Groups](shortcut_software/apis/groups.py)

<details>
<summary><code>def create_group(body: CreateGroup | CreateGroupDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3GroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.create_group(CreateGroup(mention_name="some example string", name="some example string"))
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.create_group(
        CreateGroup(mention_name="some example string", name="some example string")
    )
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateGroup](shortcut_software/models/create_group.py) \| [CreateGroupDict](shortcut_software/models/create_group.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3GroupsResponse](shortcut_software/models/api_v3_groups_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateGroupErrorBody](shortcut_software/errors/create_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[UnusableEntitlementError](shortcut_software/models/unusable_entitlement_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group(group_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3GroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.get_group(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.get_group(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_public_id</code> | <code>UUID</code> | The unique ID of the Group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3GroupsResponse](shortcut_software/models/api_v3_groups_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetGroupErrorBody](shortcut_software/errors/get_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_stories(group_public_id: UUID, *, limit: int | None = None, offset: int | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the Stories assigned to the Group. (By default, limited to 1,000).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.list_group_stories(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.list_group_stories(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_public_id</code> | <code>UUID</code> | The unique ID of the Group. |
| <code>limit</code> | <code>int \| None</code> | The maximum number of results to return. (Defaults to 1000, max 1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | The offset at which to begin returning results. (Defaults to 0)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListGroupStoriesErrorBody](shortcut_software/errors/list_group_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(*, archived: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[Group]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A group in our API maps to a "Team" within the Shortcut Product. A Team is a collection of Users that can be associated to Stories, Epics, and Iterations within Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.list_groups()
    # TODO: Handle 'response' of type list[Group]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.list_groups()
    # TODO: Handle 'response' of type list[Group]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>archived</code> | <code>bool \| None</code> | Filter groups by their archived state. If true, returns only archived groups. If false, returns only unarchived groups. If not provided, returns all groups<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Group](shortcut_software/models/group.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListGroupsErrorBody](shortcut_software/errors/list_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(group_public_id: UUID, body: UpdateGroup | UpdateGroupDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3GroupsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.groups.update_group(UUID("00000000-0000-0000-0000-000000000000"), UpdateGroup())
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.groups.update_group(UUID("00000000-0000-0000-0000-000000000000"), UpdateGroup())
    # TODO: Handle 'response' of type ApiV3GroupsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_public_id</code> | <code>UUID</code> | The unique ID of the Group. |
| <code>body</code> | <code>[UpdateGroup](shortcut_software/models/update_group.py) \| [UpdateGroupDict](shortcut_software/models/update_group.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3GroupsResponse](shortcut_software/models/api_v3_groups_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateGroupErrorBody](shortcut_software/errors/update_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[UnusableEntitlementError](shortcut_software/models/unusable_entitlement_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HealthApi

> Source: [HealthApi](shortcut_software/apis/health_api.py)

<details>
<summary><code>def update_health(health_public_id: UUID, body: UpdateHealth | UpdateHealthDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3HealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing health status by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.health_api.update_health(UUID("00000000-0000-0000-0000-000000000000"), UpdateHealth())
    # TODO: Handle 'response' of type ApiV3HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.health_api.update_health(UUID("00000000-0000-0000-0000-000000000000"), UpdateHealth())
    # TODO: Handle 'response' of type ApiV3HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>health_public_id</code> | <code>UUID</code> | The unique ID of the Health record. |
| <code>body</code> | <code>[UpdateHealth](shortcut_software/models/update_health.py) \| [UpdateHealthDict](shortcut_software/models/update_health.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3HealthResponse](shortcut_software/models/api_v3_health_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateHealthErrorBody](shortcut_software/errors/update_health_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Integrations

> Source: [Integrations](shortcut_software/apis/integrations.py)

<details>
<summary><code>def create_generic_integration(body: CreateGenericIntegration | CreateGenericIntegrationDict, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.integrations.create_generic_integration(CreateGenericIntegration(webhook_url="some example string"))
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGenericIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.integrations.create_generic_integration(
        CreateGenericIntegration(webhook_url="some example string")
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGenericIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateGenericIntegration](shortcut_software/models/create_generic_integration.py) \| [CreateGenericIntegrationDict](shortcut_software/models/create_generic_integration.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateGenericIntegrationErrorBody](shortcut_software/errors/create_generic_integration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_generic_integration(integration_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.integrations.delete_generic_integration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGenericIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.integrations.delete_generic_integration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGenericIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>integration_public_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteGenericIntegrationErrorBody](shortcut_software/errors/delete_generic_integration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_generic_integration(integration_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.integrations.get_generic_integration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGenericIntegrationErrorBody
```

**Async**

```python
try:
    await async_client.integrations.get_generic_integration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGenericIntegrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>integration_public_id</code> | <code>int</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetGenericIntegrationErrorBody](shortcut_software/errors/get_generic_integration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IterationsApi

> Source: [IterationsApi](shortcut_software/apis/iterations_api.py)

<details>
<summary><code>def create_iteration(body: CreateIteration | CreateIterationDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3IterationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.iterations_api.create_iteration(
        CreateIteration(name="some example string", start_date="some example string", end_date="some example string")
    )
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIterationErrorBody
```

**Async**

```python
try:
    response = await async_client.iterations_api.create_iteration(
        CreateIteration(name="some example string", start_date="some example string", end_date="some example string")
    )
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateIteration](shortcut_software/models/create_iteration.py) \| [CreateIterationDict](shortcut_software/models/create_iteration.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3IterationsResponse](shortcut_software/models/api_v3_iterations_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateIterationErrorBody](shortcut_software/errors/create_iteration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_iteration(iteration_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.iterations_api.delete_iteration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIterationErrorBody
```

**Async**

```python
try:
    await async_client.iterations_api.delete_iteration(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>iteration_public_id</code> | <code>int</code> | The unique ID of the Iteration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteIterationErrorBody](shortcut_software/errors/delete_iteration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_iterations(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables Iterations for the current workspace

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.iterations_api.disable_iterations()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableIterationsErrorBody
```

**Async**

```python
try:
    await async_client.iterations_api.disable_iterations()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableIterationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DisableIterationsErrorBody](shortcut_software/errors/disable_iterations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_iterations(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables Iterations for the current workspace

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.iterations_api.enable_iterations()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableIterationsErrorBody
```

**Async**

```python
try:
    await async_client.iterations_api.enable_iterations()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableIterationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[EnableIterationsErrorBody](shortcut_software/errors/enable_iterations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_iteration(iteration_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3IterationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.iterations_api.get_iteration(1)
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIterationErrorBody
```

**Async**

```python
try:
    response = await async_client.iterations_api.get_iteration(1)
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>iteration_public_id</code> | <code>int</code> | The unique ID of the Iteration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3IterationsResponse](shortcut_software/models/api_v3_iterations_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetIterationErrorBody](shortcut_software/errors/get_iteration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_iteration_stories(iteration_public_id: int, *, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all Stories in an Iteration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.iterations_api.list_iteration_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIterationStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.iterations_api.list_iteration_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIterationStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>iteration_public_id</code> | <code>int</code> | The unique ID of the Iteration. |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Stories with their descriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListIterationStoriesErrorBody](shortcut_software/errors/list_iteration_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_iterations(*, request_options: RequestOptionsOrDict | None = None) -> list[IterationSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.iterations_api.list_iterations()
    # TODO: Handle 'response' of type list[IterationSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIterationsErrorBody
```

**Async**

```python
try:
    response = await async_client.iterations_api.list_iterations()
    # TODO: Handle 'response' of type list[IterationSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIterationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[IterationSlim](shortcut_software/models/iteration_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListIterationsErrorBody](shortcut_software/errors/list_iterations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_iteration(iteration_public_id: int, body: UpdateIteration | UpdateIterationDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3IterationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.iterations_api.update_iteration(1, UpdateIteration())
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIterationErrorBody
```

**Async**

```python
try:
    response = await async_client.iterations_api.update_iteration(1, UpdateIteration())
    # TODO: Handle 'response' of type ApiV3IterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIterationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>iteration_public_id</code> | <code>int</code> | The unique ID of the Iteration. |
| <code>body</code> | <code>[UpdateIteration](shortcut_software/models/update_iteration.py) \| [UpdateIterationDict](shortcut_software/models/update_iteration.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3IterationsResponse](shortcut_software/models/api_v3_iterations_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateIterationErrorBody](shortcut_software/errors/update_iteration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## KeyResults

> Source: [KeyResults](shortcut_software/apis/key_results.py)

<details>
<summary><code>def get_key_result(key_result_public_id: UUID, *, request_options: RequestOptionsOrDict | None = None) -> KeyResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Key Result returns information about a chosen Key Result.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.key_results.get_key_result(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type KeyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyResultErrorBody
```

**Async**

```python
try:
    response = await async_client.key_results.get_key_result(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type KeyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetKeyResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_result_public_id</code> | <code>UUID</code> | The ID of the Key Result. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[KeyResult](shortcut_software/models/key_result.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetKeyResultErrorBody](shortcut_software/errors/get_key_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_key_result(key_result_public_id: UUID, body: UpdateKeyResult | UpdateKeyResultDict, *, request_options: RequestOptionsOrDict | None = None) -> KeyResult</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Key Result allows updating a Key Result's name or initial, observed, or target values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.key_results.update_key_result(UUID("00000000-0000-0000-0000-000000000000"), UpdateKeyResult())
    # TODO: Handle 'response' of type KeyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateKeyResultErrorBody
```

**Async**

```python
try:
    response = await async_client.key_results.update_key_result(
        UUID("00000000-0000-0000-0000-000000000000"), UpdateKeyResult()
    )
    # TODO: Handle 'response' of type KeyResult
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateKeyResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>key_result_public_id</code> | <code>UUID</code> | The ID of the Key Result. |
| <code>body</code> | <code>[UpdateKeyResult](shortcut_software/models/update_key_result.py) \| [UpdateKeyResultDict](shortcut_software/models/update_key_result.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[KeyResult](shortcut_software/models/key_result.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateKeyResultErrorBody](shortcut_software/errors/update_key_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Labels

> Source: [Labels](shortcut_software/apis/labels.py)

<details>
<summary><code>def create_label(body: ApiV3LabelsRequest | ApiV3LabelsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LabelsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Label allows you to create a new Label in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.create_label(ApiV3LabelsRequest(name="some example string"))
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLabelErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.create_label(ApiV3LabelsRequest(name="some example string"))
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV3LabelsRequest](shortcut_software/models/api_v3_labels_request.py) \| [ApiV3LabelsRequestDict](shortcut_software/models/api_v3_labels_request.py)</code> | Request parameters for creating a Label on a Shortcut Story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LabelsResponse](shortcut_software/models/api_v3_labels_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateLabelErrorBody](shortcut_software/errors/create_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_label(label_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Label can be used to delete any Label.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.labels.delete_label(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLabelErrorBody
```

**Async**

```python
try:
    await async_client.labels.delete_label(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>label_public_id</code> | <code>int</code> | The unique ID of the Label. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteLabelErrorBody](shortcut_software/errors/delete_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_label(label_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LabelsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Label returns information about the selected Label.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.get_label(1)
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLabelErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.get_label(1)
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>label_public_id</code> | <code>int</code> | The unique ID of the Label. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LabelsResponse](shortcut_software/models/api_v3_labels_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetLabelErrorBody](shortcut_software/errors/get_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_label_epics(label_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[EpicSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all of the Epics with the Label.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.list_label_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.list_label_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>label_public_id</code> | <code>int</code> | The unique ID of the Label. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EpicSlim](shortcut_software/models/epic_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListLabelEpicsErrorBody](shortcut_software/errors/list_label_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_label_stories(label_public_id: int, *, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all of the Stories with the Label.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.list_label_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.list_label_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>label_public_id</code> | <code>int</code> | The unique ID of the Label. |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Stories with their descriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListLabelStoriesErrorBody](shortcut_software/errors/list_label_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_labels(*, slim: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[Label]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Labels returns a list of all Labels and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.list_labels()
    # TODO: Handle 'response' of type list[Label]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelsErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.list_labels()
    # TODO: Handle 'response' of type list[Label]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLabelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>slim</code> | <code>bool \| None</code> | A true/false boolean indicating if the slim versions of the Label should be returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Label](shortcut_software/models/label.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListLabelsErrorBody](shortcut_software/errors/list_labels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_label(label_public_id: int, body: UpdateLabel | UpdateLabelDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LabelsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Label allows you to replace a Label name with another name. If you try to name a Label something that already exists, you will receive a 422 response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.labels.update_label(1, UpdateLabel())
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLabelErrorBody
```

**Async**

```python
try:
    response = await async_client.labels.update_label(1, UpdateLabel())
    # TODO: Handle 'response' of type ApiV3LabelsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>label_public_id</code> | <code>int</code> | The unique ID of the Label you wish to update. |
| <code>body</code> | <code>[UpdateLabel](shortcut_software/models/update_label.py) \| [UpdateLabelDict](shortcut_software/models/update_label.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LabelsResponse](shortcut_software/models/api_v3_labels_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateLabelErrorBody](shortcut_software/errors/update_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LinkedFiles

> Source: [LinkedFiles](shortcut_software/apis/linked_files.py)

<details>
<summary><code>def create_linked_file(body: CreateLinkedFile | CreateLinkedFileDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LinkedFilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Linked File allows you to create a new Linked File in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.linked_files.create_linked_file(
        CreateLinkedFile(name="some example string", type_=Type1.GOOGLE, url="some example string")
    )
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLinkedFileErrorBody
```

**Async**

```python
try:
    response = await async_client.linked_files.create_linked_file(
        CreateLinkedFile(name="some example string", type_=Type1.GOOGLE, url="some example string")
    )
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateLinkedFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateLinkedFile](shortcut_software/models/create_linked_file.py) \| [CreateLinkedFileDict](shortcut_software/models/create_linked_file.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LinkedFilesResponse](shortcut_software/models/api_v3_linked_files_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateLinkedFileErrorBody](shortcut_software/errors/create_linked_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_linked_file(linked_file_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Linked File can be used to delete any previously attached Linked-File.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.linked_files.delete_linked_file(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLinkedFileErrorBody
```

**Async**

```python
try:
    await async_client.linked_files.delete_linked_file(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteLinkedFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>linked_file_public_id</code> | <code>int</code> | The unique identifier of the linked file. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteLinkedFileErrorBody](shortcut_software/errors/delete_linked_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_linked_file(linked_file_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LinkedFilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get File returns information about the selected Linked File.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.linked_files.get_linked_file(1)
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinkedFileErrorBody
```

**Async**

```python
try:
    response = await async_client.linked_files.get_linked_file(1)
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLinkedFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>linked_file_public_id</code> | <code>int</code> | The unique identifier of the linked file. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LinkedFilesResponse](shortcut_software/models/api_v3_linked_files_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetLinkedFileErrorBody](shortcut_software/errors/get_linked_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_linked_files(*, request_options: RequestOptionsOrDict | None = None) -> list[LinkedFile]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Linked Files returns a list of all Linked-Files and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.linked_files.list_linked_files()
    # TODO: Handle 'response' of type list[LinkedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinkedFilesErrorBody
```

**Async**

```python
try:
    response = await async_client.linked_files.list_linked_files()
    # TODO: Handle 'response' of type list[LinkedFile]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLinkedFilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[LinkedFile](shortcut_software/models/linked_file.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListLinkedFilesErrorBody](shortcut_software/errors/list_linked_files_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_linked_file(linked_file_public_id: int, body: UpdateLinkedFile | UpdateLinkedFileDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3LinkedFilesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updated Linked File allows you to update properties of a previously attached Linked-File.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.linked_files.update_linked_file(1, UpdateLinkedFile())
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLinkedFileErrorBody
```

**Async**

```python
try:
    response = await async_client.linked_files.update_linked_file(1, UpdateLinkedFile())
    # TODO: Handle 'response' of type ApiV3LinkedFilesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateLinkedFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>linked_file_public_id</code> | <code>int</code> | The unique identifier of the linked file. |
| <code>body</code> | <code>[UpdateLinkedFile](shortcut_software/models/update_linked_file.py) \| [UpdateLinkedFileDict](shortcut_software/models/update_linked_file.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3LinkedFilesResponse](shortcut_software/models/api_v3_linked_files_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateLinkedFileErrorBody](shortcut_software/errors/update_linked_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MemberApi

> Source: [MemberApi](shortcut_software/apis/member_api.py)

<details>
<summary><code>def get_current_member_info(*, request_options: RequestOptionsOrDict | None = None) -> MemberInfo</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the authenticated member.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.member_api.get_current_member_info()
    # TODO: Handle 'response' of type MemberInfo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentMemberInfoErrorBody
```

**Async**

```python
try:
    response = await async_client.member_api.get_current_member_info()
    # TODO: Handle 'response' of type MemberInfo
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentMemberInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[MemberInfo](shortcut_software/models/member_info.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetCurrentMemberInfoErrorBody](shortcut_software/errors/get_current_member_info_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Members

> Source: [Members](shortcut_software/apis/members.py)

<details>
<summary><code>def get_member(member_public_id: UUID, *, org_public_id: UUID | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3MembersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a Member.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.get_member(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3MembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
```

**Async**

```python
try:
    response = await async_client.members.get_member(UUID("00000000-0000-0000-0000-000000000000"))
    # TODO: Handle 'response' of type ApiV3MembersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>member_public_id</code> | <code>UUID</code> | The Member's unique ID. |
| <code>org_public_id</code> | <code>UUID \| None</code> | The unique ID of the Organization to limit the lookup to.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3MembersResponse](shortcut_software/models/api_v3_members_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetMemberErrorBody](shortcut_software/errors/get_member_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_members(*, org_public_id: UUID | None = None, disabled: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[Member]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about members of the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.members.list_members()
    # TODO: Handle 'response' of type list[Member]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

**Async**

```python
try:
    response = await async_client.members.list_members()
    # TODO: Handle 'response' of type list[Member]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>org_public_id</code> | <code>UUID \| None</code> | The unique ID of the Organization to limit the list to.<br>**Default**: <code>None</code> |
| <code>disabled</code> | <code>bool \| None</code> | Filter members by their disabled state. If true, return only disabled members. If false, return only enabled members.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Member](shortcut_software/models/member.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListMembersErrorBody](shortcut_software/errors/list_members_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MilestonesApi

> Source: [MilestonesApi](shortcut_software/apis/milestones_api.py)

<details>
<summary><code>def create_milestone(body: CreateMilestone | CreateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3MilestonesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'Create Objective') Create Milestone allows you to create a new Milestone in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.milestones_api.create_milestone(CreateMilestone(name="some example string"))
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMilestoneErrorBody
```

**Async**

```python
try:
    response = await async_client.milestones_api.create_milestone(CreateMilestone(name="some example string"))
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMilestoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateMilestone](shortcut_software/models/create_milestone.py) \| [CreateMilestoneDict](shortcut_software/models/create_milestone.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3MilestonesResponse](shortcut_software/models/api_v3_milestones_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateMilestoneErrorBody](shortcut_software/errors/create_milestone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[UnusableEntitlementError](shortcut_software/models/unusable_entitlement_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_milestone(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'Delete Objective') Delete Milestone can be used to delete any Milestone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.milestones_api.delete_milestone(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMilestoneErrorBody
```

**Async**

```python
try:
    await async_client.milestones_api.delete_milestone(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMilestoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>milestone_public_id</code> | <code>int</code> | The ID of the Milestone. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteMilestoneErrorBody](shortcut_software/errors/delete_milestone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_milestone(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3MilestonesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'Get Objective') Get Milestone returns information about a chosen Milestone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.milestones_api.get_milestone(1)
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMilestoneErrorBody
```

**Async**

```python
try:
    response = await async_client.milestones_api.get_milestone(1)
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMilestoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>milestone_public_id</code> | <code>int</code> | The ID of the Milestone. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3MilestonesResponse](shortcut_software/models/api_v3_milestones_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetMilestoneErrorBody](shortcut_software/errors/get_milestone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_milestone_epics(milestone_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[EpicSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'List Objective Epics') List all of the Epics within the Milestone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.milestones_api.list_milestone_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMilestoneEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.milestones_api.list_milestone_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMilestoneEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>milestone_public_id</code> | <code>int</code> | The ID of the Milestone. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EpicSlim](shortcut_software/models/epic_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListMilestoneEpicsErrorBody](shortcut_software/errors/list_milestone_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_milestones(*, request_options: RequestOptionsOrDict | None = None) -> list[Milestone]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'List Objectives') List Milestones returns a list of all Milestones and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.milestones_api.list_milestones()
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMilestonesErrorBody
```

**Async**

```python
try:
    response = await async_client.milestones_api.list_milestones()
    # TODO: Handle 'response' of type list[Milestone]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListMilestonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Milestone](shortcut_software/models/milestone.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListMilestonesErrorBody](shortcut_software/errors/list_milestones_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_milestone(milestone_public_id: int, body: UpdateMilestone | UpdateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3MilestonesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

(Deprecated: Use 'Update Objective') Update Milestone can be used to update Milestone properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.milestones_api.update_milestone(1, UpdateMilestone())
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMilestoneErrorBody
```

**Async**

```python
try:
    response = await async_client.milestones_api.update_milestone(1, UpdateMilestone())
    # TODO: Handle 'response' of type ApiV3MilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMilestoneErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>milestone_public_id</code> | <code>int</code> | The ID of the Milestone. |
| <code>body</code> | <code>[UpdateMilestone](shortcut_software/models/update_milestone.py) \| [UpdateMilestoneDict](shortcut_software/models/update_milestone.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3MilestonesResponse](shortcut_software/models/api_v3_milestones_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateMilestoneErrorBody](shortcut_software/errors/update_milestone_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Objectives

> Source: [Objectives](shortcut_software/apis/objectives.py)

<details>
<summary><code>def create_objective(body: CreateMilestone | CreateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ObjectivesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Objective allows you to create a new Objective in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.create_objective(CreateMilestone(name="some example string"))
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateObjectiveErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.create_objective(CreateMilestone(name="some example string"))
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateMilestone](shortcut_software/models/create_milestone.py) \| [CreateMilestoneDict](shortcut_software/models/create_milestone.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ObjectivesResponse](shortcut_software/models/api_v3_objectives_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateObjectiveErrorBody](shortcut_software/errors/create_objective_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| 403 | <code>[UnusableEntitlementError](shortcut_software/models/unusable_entitlement_error.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_objective_health(objective_public_id: int, body: CreateEpicHealth | CreateEpicHealthDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ObjectivesHealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new health status for the specified Objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.create_objective_health(1, CreateEpicHealth(status=Status1.AT_RISK))
    # TODO: Handle 'response' of type ApiV3ObjectivesHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateObjectiveHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.create_objective_health(1, CreateEpicHealth(status=Status1.AT_RISK))
    # TODO: Handle 'response' of type ApiV3ObjectivesHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateObjectiveHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The unique ID of the Objective. |
| <code>body</code> | <code>[CreateEpicHealth](shortcut_software/models/create_epic_health.py) \| [CreateEpicHealthDict](shortcut_software/models/create_epic_health.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ObjectivesHealthResponse](shortcut_software/models/api_v3_objectives_health_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateObjectiveHealthErrorBody](shortcut_software/errors/create_objective_health_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_objective(objective_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Objective can be used to delete any Objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.objectives.delete_objective(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteObjectiveErrorBody
```

**Async**

```python
try:
    await async_client.objectives.delete_objective(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The ID of the Objective. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteObjectiveErrorBody](shortcut_software/errors/delete_objective_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_objective(objective_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ObjectivesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Objective returns information about a chosen Objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.get_objective(1)
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetObjectiveErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.get_objective(1)
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The ID of the Objective. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ObjectivesResponse](shortcut_software/models/api_v3_objectives_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetObjectiveErrorBody](shortcut_software/errors/get_objective_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_objective_health(objective_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ObjectivesHealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the current health for the specified Objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.get_objective_health(1)
    # TODO: Handle 'response' of type ApiV3ObjectivesHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetObjectiveHealthErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.get_objective_health(1)
    # TODO: Handle 'response' of type ApiV3ObjectivesHealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetObjectiveHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The unique ID of the Objective. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ObjectivesHealthResponse](shortcut_software/models/api_v3_objectives_health_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetObjectiveHealthErrorBody](shortcut_software/errors/get_objective_health_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_objective_epics(objective_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[EpicSlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all of the Epics within the Objective.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.list_objective_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectiveEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.list_objective_epics(1)
    # TODO: Handle 'response' of type list[EpicSlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectiveEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The ID of the Objective. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[EpicSlim](shortcut_software/models/epic_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListObjectiveEpicsErrorBody](shortcut_software/errors/list_objective_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_objective_healths(objective_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[Health]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the history of health statuses for the specified Objective, most recent first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.list_objective_healths(1)
    # TODO: Handle 'response' of type list[Health]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectiveHealthsErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.list_objective_healths(1)
    # TODO: Handle 'response' of type list[Health]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectiveHealthsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The unique ID of the Objective. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Health](shortcut_software/models/health.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListObjectiveHealthsErrorBody](shortcut_software/errors/list_objective_healths_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_objectives(*, request_options: RequestOptionsOrDict | None = None) -> list[Objective]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Objectives returns a list of all Objectives and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.list_objectives()
    # TODO: Handle 'response' of type list[Objective]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectivesErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.list_objectives()
    # TODO: Handle 'response' of type list[Objective]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListObjectivesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Objective](shortcut_software/models/objective.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListObjectivesErrorBody](shortcut_software/errors/list_objectives_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_objective(objective_public_id: int, body: UpdateMilestone | UpdateMilestoneDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ObjectivesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Objective can be used to update Objective properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.objectives.update_objective(1, UpdateMilestone())
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateObjectiveErrorBody
```

**Async**

```python
try:
    response = await async_client.objectives.update_objective(1, UpdateMilestone())
    # TODO: Handle 'response' of type ApiV3ObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateObjectiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>objective_public_id</code> | <code>int</code> | The ID of the Objective. |
| <code>body</code> | <code>[UpdateMilestone](shortcut_software/models/update_milestone.py) \| [UpdateMilestoneDict](shortcut_software/models/update_milestone.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ObjectivesResponse](shortcut_software/models/api_v3_objectives_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateObjectiveErrorBody](shortcut_software/errors/update_objective_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Projects

> Source: [Projects](shortcut_software/apis/projects.py)

<details>
<summary><code>def create_project(body: CreateProject | CreateProjectDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ProjectsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Project is used to create a new Shortcut Project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.create_project(CreateProject(name="some example string", team_id=1))
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.create_project(CreateProject(name="some example string", team_id=1))
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateProject](shortcut_software/models/create_project.py) \| [CreateProjectDict](shortcut_software/models/create_project.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ProjectsResponse](shortcut_software/models/api_v3_projects_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateProjectErrorBody](shortcut_software/errors/create_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project(project_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Project can be used to delete a Project. Projects can only be deleted if all associated Stories are moved or deleted. In the case that the Project cannot be deleted, you will receive a 422 response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.projects.delete_project(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
```

**Async**

```python
try:
    await async_client.projects.delete_project(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>project_public_id</code> | <code>int</code> | The unique ID of the Project. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteProjectErrorBody](shortcut_software/errors/delete_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_project(project_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ProjectsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Project returns information about the selected Project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.get_project(1)
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.get_project(1)
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>project_public_id</code> | <code>int</code> | The unique ID of the Project. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ProjectsResponse](shortcut_software/models/api_v3_projects_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetProjectErrorBody](shortcut_software/errors/get_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_projects(*, request_options: RequestOptionsOrDict | None = None) -> list[Project]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Projects returns a list of all Projects and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.list_projects()
    # TODO: Handle 'response' of type list[Project]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.list_projects()
    # TODO: Handle 'response' of type list[Project]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Project](shortcut_software/models/project.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListProjectsErrorBody](shortcut_software/errors/list_projects_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stories(project_public_id: int, *, includes_description: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Stories returns a list of all Stories in a selected Project and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.list_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.list_stories(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>project_public_id</code> | <code>int</code> | The unique ID of the Project. |
| <code>includes_description</code> | <code>bool \| None</code> | A true/false boolean indicating whether to return Stories with their descriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListStoriesErrorBody](shortcut_software/errors/list_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project(project_public_id: int, body: UpdateProject | UpdateProjectDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3ProjectsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Project can be used to change properties of a Project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.projects.update_project(1, UpdateProject())
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
```

**Async**

```python
try:
    response = await async_client.projects.update_project(1, UpdateProject())
    # TODO: Handle 'response' of type ApiV3ProjectsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>project_public_id</code> | <code>int</code> | The unique ID of the Project. |
| <code>body</code> | <code>[UpdateProject](shortcut_software/models/update_project.py) \| [UpdateProjectDict](shortcut_software/models/update_project.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3ProjectsResponse](shortcut_software/models/api_v3_projects_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateProjectErrorBody](shortcut_software/errors/update_project_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Repositories

> Source: [Repositories](shortcut_software/apis/repositories.py)

<details>
<summary><code>def get_repository(repo_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3RepositoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Repository returns information about the selected Repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.repositories.get_repository(1)
    # TODO: Handle 'response' of type ApiV3RepositoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.get_repository(1)
    # TODO: Handle 'response' of type ApiV3RepositoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>repo_public_id</code> | <code>int</code> | The unique ID of the Repository. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3RepositoriesResponse](shortcut_software/models/api_v3_repositories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetRepositoryErrorBody](shortcut_software/errors/get_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories(*, request_options: RequestOptionsOrDict | None = None) -> list[Repository]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Repositories returns a list of all Repositories and their attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.repositories.list_repositories()
    # TODO: Handle 'response' of type list[Repository]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.repositories.list_repositories()
    # TODO: Handle 'response' of type list[Repository]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Repository](shortcut_software/models/repository.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListRepositoriesErrorBody](shortcut_software/errors/list_repositories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Search

> Source: [Search](shortcut_software/apis/search.py)

<details>
<summary><code>def search(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search lets you search Epics and Stories based on desired parameters. Since ordering of the results can change over time (due to search ranking decay, new Epics and Stories being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search("some example string")
    # TODO: Handle 'response' of type ApiV3SearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search("some example string")
    # TODO: Handle 'response' of type ApiV3SearchResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchResponse](shortcut_software/models/api_v3_search_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchErrorBody](shortcut_software/errors/search_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3Search400ErrorSearch](shortcut_software/models/api_v3_search400_error_search.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_documents(title: str, *, archived: bool | None = None, created_by_me: bool | None = None, followed_by_me: bool | None = None, page_size: int | None = None, next_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchDocumentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Documents lets you search Documents based on desired parameters.
Supports structured filters: title, archived, created_by_me, followed_by_me.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_documents("some example string")
    # TODO: Handle 'response' of type ApiV3SearchDocumentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchDocumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_documents("some example string")
    # TODO: Handle 'response' of type ApiV3SearchDocumentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchDocumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>title</code> | <code>str</code> | Search text to match against document titles. Supports fuzzy matching. Required. |
| <code>archived</code> | <code>bool \| None</code> | When true, find archived documents. When false, find non-archived documents.<br>**Default**: <code>None</code> |
| <code>created_by_me</code> | <code>bool \| None</code> | When true, find documents created by the current user. When false, find documents NOT created by current user.<br>**Default**: <code>None</code> |
| <code>followed_by_me</code> | <code>bool \| None</code> | When true, find documents that the current user is following. When false, find documents NOT followed.<br>**Default**: <code>None</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchDocumentsResponse](shortcut_software/models/api_v3_search_documents_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchDocumentsErrorBody](shortcut_software/errors/search_documents_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchDocuments400ErrorSearchDocuments](shortcut_software/models/api_v3_search_documents400_error_search_documents.py)</code> |
| 403 | <code>[DisabledFeatureError](shortcut_software/models/disabled_feature_error.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_epics(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchEpicsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Epics lets you search Epics based on desired parameters. Since ordering of stories can change over time (due to search ranking decay, new Epics being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_epics("some example string")
    # TODO: Handle 'response' of type ApiV3SearchEpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchEpicsErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_epics("some example string")
    # TODO: Handle 'response' of type ApiV3SearchEpicsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchEpicsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchEpicsResponse](shortcut_software/models/api_v3_search_epics_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchEpicsErrorBody](shortcut_software/errors/search_epics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchEpics400ErrorSearchEpics](shortcut_software/models/api_v3_search_epics400_error_search_epics.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_iterations(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchIterationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Iterations lets you search Iterations based on desired parameters. Since ordering of results can change over time (due to search ranking decay, new Iterations being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_iterations("some example string")
    # TODO: Handle 'response' of type ApiV3SearchIterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchIterationsErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_iterations("some example string")
    # TODO: Handle 'response' of type ApiV3SearchIterationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchIterationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchIterationsResponse](shortcut_software/models/api_v3_search_iterations_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchIterationsErrorBody](shortcut_software/errors/search_iterations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchIterations400ErrorSearchIterations](shortcut_software/models/api_v3_search_iterations400_error_search_iterations.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_milestones(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchMilestonesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Milestones lets you search Milestones based on desired parameters. Since ordering of results can change over time (due to search ranking decay, new Milestones being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_milestones("some example string")
    # TODO: Handle 'response' of type ApiV3SearchMilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchMilestonesErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_milestones("some example string")
    # TODO: Handle 'response' of type ApiV3SearchMilestonesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchMilestonesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchMilestonesResponse](shortcut_software/models/api_v3_search_milestones_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchMilestonesErrorBody](shortcut_software/errors/search_milestones_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchMilestones400ErrorSearchMilestones](shortcut_software/models/api_v3_search_milestones400_error_search_milestones.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_objectives(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchObjectivesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Objectives lets you search Objectives based on desired parameters. Since ordering of results can change over time (due to search ranking decay, new Objectives being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_objectives("some example string")
    # TODO: Handle 'response' of type ApiV3SearchObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchObjectivesErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_objectives("some example string")
    # TODO: Handle 'response' of type ApiV3SearchObjectivesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchObjectivesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchObjectivesResponse](shortcut_software/models/api_v3_search_objectives_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchObjectivesErrorBody](shortcut_software/errors/search_objectives_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchObjectives400ErrorSearchObjectives](shortcut_software/models/api_v3_search_objectives400_error_search_objectives.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_stories(query: str, *, page_size: int | None = None, detail: DetailVariantZatlyhOrStr | None = None, next_: str | None = None, entity_types: list[EntityTypeOrStr] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiV3SearchStoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Stories lets you search Stories based on desired parameters. Since ordering of stories can change over time (due to search ranking decay, new stories being created), the `next` value from the previous response can be used as the path and query string for the next page to ensure stable ordering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.search.search_stories("some example string")
    # TODO: Handle 'response' of type ApiV3SearchStoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.search.search_stories("some example string")
    # TODO: Handle 'response' of type ApiV3SearchStoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SearchStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | See our help center article on [search operators](https://help.shortcut.com/hc/en-us/articles/360000046646-Search-Operators) |
| <code>page_size</code> | <code>int \| None</code> | The number of search results to include in a page. Minimum of 1 and maximum of 250.<br>**Default**: <code>None</code> |
| <code>detail</code> | <code>[DetailVariantZatlyhOrStr](shortcut_software/models/enums/detail_variant_zatlyh.py) \| None</code> | The amount of detail included in each result item.<br>   "full" will include all descriptions and comments and more fields on<br>   related items such as pull requests, branches and tasks.<br>   "slim" omits larger fulltext fields such as descriptions and comments<br>   and only references related items by id.<br>   The default is "full".<br>**Default**: <code>None</code> |
| <code>next_</code> | <code>str \| None</code> | The next page token.<br>**Default**: <code>None</code> |
| <code>entity_types</code> | <code>list&#91;[EntityTypeOrStr](shortcut_software/models/enums/entity_type.py)&#93; \| None</code> | A collection of entity_types to search. Defaults to story and epic. Supports: epic, iteration, objective, story.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3SearchStoriesResponse](shortcut_software/models/api_v3_search_stories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[SearchStoriesErrorBody](shortcut_software/errors/search_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ApiV3SearchStories400ErrorSearchStories](shortcut_software/models/api_v3_search_stories400_error_search_stories.py)</code> |
| 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StoriesApi

> Source: [StoriesApi](shortcut_software/apis/stories_api.py)

<details>
<summary><code>def create_multiple_stories(body: CreateStories | CreateStoriesDict, *, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Multiple Stories allows you to create multiple stories in a single request using the same syntax as Create Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_multiple_stories(
        CreateStories(stories=[CreateStoryParams(name="some example string")])
    )
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMultipleStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_multiple_stories(
        CreateStories(stories=[CreateStoryParams(name="some example string")])
    )
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateMultipleStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStories](shortcut_software/models/create_stories.py) \| [CreateStoriesDict](shortcut_software/models/create_stories.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateMultipleStoriesErrorBody](shortcut_software/errors/create_multiple_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_story(body: ApiV3StoriesRequest | ApiV3StoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Story is used to add a new story to your Shortcut Workspace.
This endpoint requires that either **workflow_state_id** or **project_id** be provided, but will reject the request if both or neither are specified. The workflow_state_id has been marked as required and is the recommended field to specify because we are in the process of sunsetting Projects in Shortcut.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_story(ApiV3StoriesRequest(name="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_story(ApiV3StoriesRequest(name="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV3StoriesRequest](shortcut_software/models/api_v3_stories_request.py) \| [ApiV3StoriesRequestDict](shortcut_software/models/api_v3_stories_request.py)</code> | Request parameters for creating a story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesResponse](shortcut_software/models/api_v3_stories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateStoryErrorBody](shortcut_software/errors/create_story_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_story_comment(story_public_id: int, body: CreateStoryComment | CreateStoryCommentDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Comment allows you to create a Comment on any Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_story_comment(1, CreateStoryComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_story_comment(1, CreateStoryComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>body</code> | <code>[CreateStoryComment](shortcut_software/models/create_story_comment.py) \| [CreateStoryCommentDict](shortcut_software/models/create_story_comment.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesCommentsResponse](shortcut_software/models/api_v3_stories_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateStoryCommentErrorBody](shortcut_software/errors/create_story_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_story_from_template(body: ApiV3StoriesFromTemplateRequest | ApiV3StoriesFromTemplateRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesFromTemplateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Story From Template is used to add a new story derived from a template to your Shortcut Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_story_from_template(
        ApiV3StoriesFromTemplateRequest(story_template_id=UUID("00000000-0000-0000-0000-000000000000"))
    )
    # TODO: Handle 'response' of type ApiV3StoriesFromTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryFromTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_story_from_template(
        ApiV3StoriesFromTemplateRequest(story_template_id=UUID("00000000-0000-0000-0000-000000000000"))
    )
    # TODO: Handle 'response' of type ApiV3StoriesFromTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryFromTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV3StoriesFromTemplateRequest](shortcut_software/models/api_v3_stories_from_template_request.py) \| [ApiV3StoriesFromTemplateRequestDict](shortcut_software/models/api_v3_stories_from_template_request.py)</code> | Request parameters for creating a story from a story template. These parameters are merged with the values derived from the template. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesFromTemplateResponse](shortcut_software/models/api_v3_stories_from_template_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateStoryFromTemplateErrorBody](shortcut_software/errors/create_story_from_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_story_reaction(story_public_id: int, comment_public_id: int, body: CreateOrDeleteStoryReaction | CreateOrDeleteStoryReactionDict, *, request_options: RequestOptionsOrDict | None = None) -> list[StoryReaction]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a reaction to a story comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_story_reaction(1, 1, CreateOrDeleteStoryReaction(emoji="some example string"))
    # TODO: Handle 'response' of type list[StoryReaction]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryReactionErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_story_reaction(
        1, 1, CreateOrDeleteStoryReaction(emoji="some example string")
    )
    # TODO: Handle 'response' of type list[StoryReaction]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryReactionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>body</code> | <code>[CreateOrDeleteStoryReaction](shortcut_software/models/create_or_delete_story_reaction.py) \| [CreateOrDeleteStoryReactionDict](shortcut_software/models/create_or_delete_story_reaction.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StoryReaction](shortcut_software/models/story_reaction.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateStoryReactionErrorBody](shortcut_software/errors/create_story_reaction_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_task(story_public_id: int, body: CreateTask | CreateTaskDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create Task is used to create a new task in a Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.create_task(1, CreateTask(description="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.create_task(1, CreateTask(description="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Task will be in. |
| <code>body</code> | <code>[CreateTask](shortcut_software/models/create_task.py) \| [CreateTaskDict](shortcut_software/models/create_task.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesTasksResponse](shortcut_software/models/api_v3_stories_tasks_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateTaskErrorBody](shortcut_software/errors/create_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_multiple_stories(content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Multiple Stories allows you to delete multiple archived stories at once.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.stories_api.delete_multiple_stories(ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMultipleStoriesErrorBody
```

**Async**

```python
try:
    await async_client.stories_api.delete_multiple_stories(ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteMultipleStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>content_type</code> | <code>[ContentTypeOrStr](shortcut_software/models/enums/content_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteMultipleStoriesErrorBody](shortcut_software/errors/delete_multiple_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_story(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Story can be used to delete any Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.stories_api.delete_story(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryErrorBody
```

**Async**

```python
try:
    await async_client.stories_api.delete_story(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteStoryErrorBody](shortcut_software/errors/delete_story_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_story_comment(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a Comment from any story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.stories_api.delete_story_comment(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryCommentErrorBody
```

**Async**

```python
try:
    await async_client.stories_api.delete_story_comment(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteStoryCommentErrorBody](shortcut_software/errors/delete_story_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_story_reaction(story_public_id: int, comment_public_id: int, content_type: ContentTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a reaction from any story comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.stories_api.delete_story_reaction(1, 1, ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryReactionErrorBody
```

**Async**

```python
try:
    await async_client.stories_api.delete_story_reaction(1, 1, ContentType.APPLICATION_JSON)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryReactionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>content_type</code> | <code>[ContentTypeOrStr](shortcut_software/models/enums/content_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteStoryReactionErrorBody](shortcut_software/errors/delete_story_reaction_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_task(story_public_id: int, task_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete Task can be used to delete any previously created Task on a Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.stories_api.delete_task(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
```

**Async**

```python
try:
    await async_client.stories_api.delete_task(1, 1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The unique ID of the Story this Task is associated with. |
| <code>task_public_id</code> | <code>int</code> | The unique ID of the Task. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteTaskErrorBody](shortcut_software/errors/delete_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_story(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Story returns information about a chosen Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.get_story(1)
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.get_story(1)
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesResponse](shortcut_software/models/api_v3_stories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetStoryErrorBody](shortcut_software/errors/get_story_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_story_comment(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Comment is used to get Comment information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.get_story_comment(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.get_story_comment(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesCommentsResponse](shortcut_software/models/api_v3_stories_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetStoryCommentErrorBody](shortcut_software/errors/get_story_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_task(story_public_id: int, task_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a chosen Task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.get_task(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.get_task(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The unique ID of the Story this Task is associated with. |
| <code>task_public_id</code> | <code>int</code> | The unique ID of the Task. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesTasksResponse](shortcut_software/models/api_v3_stories_tasks_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetTaskErrorBody](shortcut_software/errors/get_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_story_comment(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[StoryComment]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Comments associated with a Story

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.list_story_comment(1)
    # TODO: Handle 'response' of type list[StoryComment]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStoryCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.list_story_comment(1)
    # TODO: Handle 'response' of type list[StoryComment]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStoryCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StoryComment](shortcut_software/models/story_comment.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListStoryCommentErrorBody](shortcut_software/errors/list_story_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_story_sub_tasks(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Story Sub tasks returns a list of all Sub-task Stories for a given parent Story.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.list_story_sub_tasks(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorySubTasksErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.list_story_sub_tasks(1)
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStorySubTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListStorySubTasksErrorBody](shortcut_software/errors/list_story_sub_tasks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_stories(body: SearchStories | SearchStoriesDict, *, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search Stories lets you search Stories based on desired parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.query_stories(SearchStories())
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type QueryStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.query_stories(SearchStories())
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type QueryStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SearchStories](shortcut_software/models/search_stories.py) \| [SearchStoriesDict](shortcut_software/models/search_stories.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[QueryStoriesErrorBody](shortcut_software/errors/query_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def story_history(story_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> list[History]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.story_history(1)
    # TODO: Handle 'response' of type list[History]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StoryHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.story_history(1)
    # TODO: Handle 'response' of type list[History]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StoryHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[History](shortcut_software/models/history.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[StoryHistoryErrorBody](shortcut_software/errors/story_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_comment_thread_from_slack(story_public_id: int, comment_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesCommentsUnlinkFromSlackResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlinks a Comment from its linked Slack thread (Comment replies and Slack replies will no longer be synced)

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.unlink_comment_thread_from_slack(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesCommentsUnlinkFromSlackResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnlinkCommentThreadFromSlackErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.unlink_comment_thread_from_slack(1, 1)
    # TODO: Handle 'response' of type ApiV3StoriesCommentsUnlinkFromSlackResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UnlinkCommentThreadFromSlackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story to unlink. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment to unlink. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesCommentsUnlinkFromSlackResponse](shortcut_software/models/api_v3_stories_comments_unlink_from_slack_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UnlinkCommentThreadFromSlackErrorBody](shortcut_software/errors/unlink_comment_thread_from_slack_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_multiple_stories(body: UpdateStories | UpdateStoriesDict, *, request_options: RequestOptionsOrDict | None = None) -> list[StorySlim]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Multiple Stories allows you to make changes to numerous stories at once.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.update_multiple_stories(UpdateStories(story_ids=[1]))
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMultipleStoriesErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.update_multiple_stories(UpdateStories(story_ids=[1]))
    # TODO: Handle 'response' of type list[StorySlim]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateMultipleStoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateStories](shortcut_software/models/update_stories.py) \| [UpdateStoriesDict](shortcut_software/models/update_stories.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[StorySlim](shortcut_software/models/story_slim.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateMultipleStoriesErrorBody](shortcut_software/errors/update_multiple_stories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_story(story_public_id: int, body: UpdateStory | UpdateStoryDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Story can be used to update Story properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.update_story(1, UpdateStory())
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.update_story(1, UpdateStory())
    # TODO: Handle 'response' of type ApiV3StoriesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The unique identifier of this story. |
| <code>body</code> | <code>[UpdateStory](shortcut_software/models/update_story.py) \| [UpdateStoryDict](shortcut_software/models/update_story.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesResponse](shortcut_software/models/api_v3_stories_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateStoryErrorBody](shortcut_software/errors/update_story_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_story_comment(story_public_id: int, comment_public_id: int, body: UpdateStoryComment | UpdateStoryCommentDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesCommentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Comment replaces the text of the existing Comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.update_story_comment(1, 1, UpdateStoryComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryCommentErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.update_story_comment(1, 1, UpdateStoryComment(text="some example string"))
    # TODO: Handle 'response' of type ApiV3StoriesCommentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The ID of the Story that the Comment is in. |
| <code>comment_public_id</code> | <code>int</code> | The ID of the Comment |
| <code>body</code> | <code>[UpdateStoryComment](shortcut_software/models/update_story_comment.py) \| [UpdateStoryCommentDict](shortcut_software/models/update_story_comment.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesCommentsResponse](shortcut_software/models/api_v3_stories_comments_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateStoryCommentErrorBody](shortcut_software/errors/update_story_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_task(story_public_id: int, task_public_id: int, body: UpdateTask | UpdateTaskDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoriesTasksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update Task can be used to update Task properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stories_api.update_task(1, 1, UpdateTask())
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

**Async**

```python
try:
    response = await async_client.stories_api.update_task(1, 1, UpdateTask())
    # TODO: Handle 'response' of type ApiV3StoriesTasksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_public_id</code> | <code>int</code> | The unique identifier of the parent Story. |
| <code>task_public_id</code> | <code>int</code> | The unique identifier of the Task you wish to update. |
| <code>body</code> | <code>[UpdateTask](shortcut_software/models/update_task.py) \| [UpdateTaskDict](shortcut_software/models/update_task.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoriesTasksResponse](shortcut_software/models/api_v3_stories_tasks_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateTaskErrorBody](shortcut_software/errors/update_task_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StoryLinks

> Source: [StoryLinks](shortcut_software/apis/story_links.py)

<details>
<summary><code>def create_story_link(body: CreateStoryLink | CreateStoryLinkDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoryLinksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Story Links (called Story Relationships in the UI) allow you create semantic relationships between two stories. The parameters read like an active voice grammatical sentence: subject -> verb -> object.

The subject story acts on the object Story; the object story is the direct object of the sentence.

The subject story "blocks", "duplicates", or "relates to" the object story. Examples:
- "story 5 blocks story 6” -- story 6 is now "blocked" until story 5 is moved to a Done workflow state.
- "story 2 duplicates story 1” -- Story 2 represents the same body of work as Story 1 (and should probably be archived).
- "story 7 relates to story 3”

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.story_links.create_story_link(CreateStoryLink(verb=Verb.BLOCKS, subject_id=1, object_id=1))
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.story_links.create_story_link(
        CreateStoryLink(verb=Verb.BLOCKS, subject_id=1, object_id=1)
    )
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStoryLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateStoryLink](shortcut_software/models/create_story_link.py) \| [CreateStoryLinkDict](shortcut_software/models/create_story_link.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoryLinksResponse](shortcut_software/models/api_v3_story_links_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[CreateStoryLinkErrorBody](shortcut_software/errors/create_story_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_story_link(story_link_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the relationship between the stories for the given Story Link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.story_links.delete_story_link(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryLinkErrorBody
```

**Async**

```python
try:
    await async_client.story_links.delete_story_link(1)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStoryLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_link_public_id</code> | <code>int</code> | The unique ID of the Story Link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[DeleteStoryLinkErrorBody](shortcut_software/errors/delete_story_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_story_link(story_link_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoryLinksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stories and their relationship for the given Story Link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.story_links.get_story_link(1)
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.story_links.get_story_link(1)
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStoryLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_link_public_id</code> | <code>int</code> | The unique ID of the Story Link. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoryLinksResponse](shortcut_software/models/api_v3_story_links_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetStoryLinkErrorBody](shortcut_software/errors/get_story_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_story_link(story_link_public_id: int, body: UpdateStoryLink | UpdateStoryLinkDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3StoryLinksResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the stories and/or the relationship for the given Story Link.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.story_links.update_story_link(1, UpdateStoryLink())
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryLinkErrorBody
```

**Async**

```python
try:
    response = await async_client.story_links.update_story_link(1, UpdateStoryLink())
    # TODO: Handle 'response' of type ApiV3StoryLinksResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStoryLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>story_link_public_id</code> | <code>int</code> | The unique ID of the Story Link. |
| <code>body</code> | <code>[UpdateStoryLink](shortcut_software/models/update_story_link.py) \| [UpdateStoryLinkDict](shortcut_software/models/update_story_link.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3StoryLinksResponse](shortcut_software/models/api_v3_story_links_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[UpdateStoryLinkErrorBody](shortcut_software/errors/update_story_link_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workflows

> Source: [Workflows](shortcut_software/apis/workflows.py)

<details>
<summary><code>def get_workflow(workflow_public_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiV3WorkflowsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Workflow returns information about a chosen Workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workflows.get_workflow(1)
    # TODO: Handle 'response' of type ApiV3WorkflowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowErrorBody
```

**Async**

```python
try:
    response = await async_client.workflows.get_workflow(1)
    # TODO: Handle 'response' of type ApiV3WorkflowsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workflow_public_id</code> | <code>int</code> | The ID of the Workflow. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiV3WorkflowsResponse](shortcut_software/models/api_v3_workflows_response.py)</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[GetWorkflowErrorBody](shortcut_software/errors/get_workflow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflows(*, request_options: RequestOptionsOrDict | None = None) -> list[Workflow]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all Workflows in the Workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.workflows.list_workflows()
    # TODO: Handle 'response' of type list[Workflow]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowsErrorBody
```

**Async**

```python
try:
    response = await async_client.workflows.list_workflows()
    # TODO: Handle 'response' of type list[Workflow]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](shortcut_software/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>list&#91;[Workflow](shortcut_software/models/workflow.py)&#93;</code> -- Resource

**OnError**: <code>[ApiError](shortcut_software/core/exceptions.py)&#91;[ListWorkflowsErrorBody](shortcut_software/errors/list_workflows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 422 | <code>[RawError](shortcut_software/core/results.py)</code> |
| anything unmapped | <code>[RawError](shortcut_software/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

