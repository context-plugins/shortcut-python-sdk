from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StatsWithNumStories(SdkBaseModel):
    num_stories: int
    """The total number of stories in this Project."""

    num_points: int
    """The total number of points in this Project."""

    num_related_documents: int
    """The total number of documents related to this Project"""


class StatsWithNumStoriesDict(TypedDict):
    num_stories: int
    num_points: int
    num_related_documents: int
