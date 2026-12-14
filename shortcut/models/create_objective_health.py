from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_create_objective_health import StatusCreateObjectiveHealthOrStr


class CreateObjectiveHealth(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    status: StatusCreateObjectiveHealthOrStr
    """The health status of the Objective."""

    text: Optional[str] = UNSET
    """The description of the Health status."""


class CreateObjectiveHealthDict(TypedDict):
    status: StatusCreateObjectiveHealthOrStr
    text: NotRequired[str]
