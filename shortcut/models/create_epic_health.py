from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_create_epic_health import StatusCreateEpicHealthOrStr


class CreateEpicHealth(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    status: StatusCreateEpicHealthOrStr
    """The health status of the Epic."""

    text: Optional[str] = UNSET
    """The description of the Health status."""


class CreateEpicHealthDict(TypedDict):
    status: StatusCreateEpicHealthOrStr
    text: NotRequired[str]
