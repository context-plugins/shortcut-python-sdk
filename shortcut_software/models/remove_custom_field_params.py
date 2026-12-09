from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveCustomFieldParams(SdkBaseModel):
    field_id: UUID
    """The unique public ID for the CustomField."""


class RemoveCustomFieldParamsDict(TypedDict):
    field_id: UUID
