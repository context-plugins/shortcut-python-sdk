from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class UpdateHealth(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    text: Optional[str] = UNSET
    """The description of the Health status."""


class UpdateHealthDict(TypedDict):
    status: NotRequired[StatusOrStr]
    text: NotRequired[str]
