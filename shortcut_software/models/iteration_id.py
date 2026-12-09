from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IterationId(SdkBaseModel):
    old: Optional[int] = UNSET
    """The old value."""

    new: Optional[int] = UNSET
    """The new value."""


class IterationIdDict(TypedDict):
    old: NotRequired[int]
    new: NotRequired[int]
