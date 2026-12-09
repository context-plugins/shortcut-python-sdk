from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Description(SdkBaseModel):
    old: OptionalNullable[str] = UNSET
    """The old value."""

    new: Optional[str] = UNSET
    """The new value."""


class DescriptionDict(TypedDict):
    old: NotRequired[str | None]
    new: NotRequired[str]
