from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .epics import Epics, EpicsDict
from .iterations import Iterations, IterationsDict
from .milestones import Milestones, MilestonesDict
from .stories import Stories, StoriesDict


class SearchResults(SdkBaseModel):
    """The results of the multi-entity search query."""

    epics: Optional[Epics] = UNSET
    stories: Optional[Stories] = UNSET
    iterations: Optional[Iterations] = UNSET
    milestones: Optional[Milestones] = UNSET


class SearchResultsDict(TypedDict):
    epics: NotRequired[EpicsDict]
    stories: NotRequired[StoriesDict]
    iterations: NotRequired[IterationsDict]
    milestones: NotRequired[MilestonesDict]
