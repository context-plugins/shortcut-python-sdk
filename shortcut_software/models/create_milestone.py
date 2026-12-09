from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .create_category_params import CreateCategoryParams, CreateCategoryParamsDict
from .enums.state import StateOrStr


class CreateMilestone(SdkBaseModel):
    name: str
    """The name of the Milestone."""

    description: Optional[str] = UNSET
    """The Milestone's description."""

    state: Optional[StateOrStr] = UNSET
    started_at_override: Optional[RFC3339DateTime] = UNSET
    """A manual override for the time/date the Milestone was started."""

    completed_at_override: Optional[RFC3339DateTime] = UNSET
    """A manual override for the time/date the Milestone was completed."""

    categories: Optional[list[CreateCategoryParams]] = UNSET
    """An array of IDs of Categories attached to the Milestone."""


class CreateMilestoneDict(TypedDict):
    name: str
    description: NotRequired[str]
    state: NotRequired[StateOrStr]
    started_at_override: NotRequired[RFC3339DateTime]
    completed_at_override: NotRequired[RFC3339DateTime]
    categories: NotRequired[list[CreateCategoryParamsDict]]
