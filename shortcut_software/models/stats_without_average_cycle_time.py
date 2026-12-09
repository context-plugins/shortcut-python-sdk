from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatsWithoutAverageCycleTime(SdkBaseModel):
    num_related_documents: int
    """The number of documents related to this Story."""


class StatsWithoutAverageCycleTimeDict(TypedDict):
    num_related_documents: int
