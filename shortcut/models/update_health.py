from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_health import StatusUpdateHealthOrStr


class UpdateHealth(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    status: Optional[StatusUpdateHealthOrStr] = UNSET
    """The health status of the Epic."""

    text: Optional[str] = UNSET
    """The description of the Health status."""


class UpdateHealthDict(TypedDict):
    status: NotRequired[StatusUpdateHealthOrStr]
    text: NotRequired[str]
