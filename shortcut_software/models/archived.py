from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Archived(SdkBaseModel):
    old: Optional[bool] = UNSET
    """The old value."""

    new: Optional[bool] = UNSET
    """The new value."""


class ArchivedDict(TypedDict):
    old: NotRequired[bool]
    new: NotRequired[bool]
