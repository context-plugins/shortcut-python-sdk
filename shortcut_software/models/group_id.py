from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupId(SdkBaseModel):
    old: Optional[UUID] = UNSET
    """The old value."""

    new: Optional[UUID] = UNSET
    """The new value."""


class GroupIdDict(TypedDict):
    old: NotRequired[UUID]
    new: NotRequired[UUID]
