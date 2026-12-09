from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CurrentObservedValue(SdkBaseModel):
    numeric_value: Optional[str] = UNSET
    """The numeric value, as a decimal string. No more than two decimal places are allowed."""

    boolean_value: Optional[bool] = UNSET
    """The boolean value."""


class CurrentObservedValueDict(TypedDict):
    numeric_value: NotRequired[str]
    boolean_value: NotRequired[bool]
