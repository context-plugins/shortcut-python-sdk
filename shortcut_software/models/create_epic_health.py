from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status1 import Status1OrStr


class CreateEpicHealth(SdkBaseModel):
    status: Status1OrStr
    text: Optional[str] = UNSET
    """The description of the Health status."""


class CreateEpicHealthDict(TypedDict):
    status: Status1OrStr
    text: NotRequired[str]
