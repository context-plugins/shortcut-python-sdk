from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateCustomFieldEnumValue(SdkBaseModel):
    id: Optional[UUID] = UNSET
    """The unique ID of an existing EnumValue within the CustomField's domain."""

    value: Optional[str] = UNSET
    """A string value within the domain of this Custom Field."""

    color_key: Optional[Any] = UNSET
    enabled: Optional[bool] = UNSET
    """Whether this EnumValue is enabled for its CustomField or not. Leaving this key out of the request leaves the
    current enabled state untouched."""


class UpdateCustomFieldEnumValueDict(TypedDict):
    id: NotRequired[UUID]
    value: NotRequired[str]
    color_key: NotRequired[Any]
    enabled: NotRequired[bool]
