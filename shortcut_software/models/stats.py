from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Stats(SdkBaseModel):
    average_cycle_time: Optional[int] = UNSET
    """The average cycle time (in seconds) of completed stories in this Milestone."""

    average_lead_time: Optional[int] = UNSET
    """The average lead time (in seconds) of completed stories in this Milestone."""

    num_related_documents: int
    """The number of related documents to this Milestone."""


class StatsDict(TypedDict):
    average_cycle_time: NotRequired[int]
    average_lead_time: NotRequired[int]
    num_related_documents: int
