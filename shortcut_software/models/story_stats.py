from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StoryStats(SdkBaseModel):
    """The stats object for Stories"""

    num_related_documents: int
    """The number of documents related to this Story."""


class StoryStatsDict(TypedDict):
    num_related_documents: int
