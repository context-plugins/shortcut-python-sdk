from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .epics import Epics, EpicsDict
from .iterations import Iterations, IterationsDict
from .milestones import Milestones, MilestonesDict
from .stories import Stories, StoriesDict


class ApiV3SearchResponse(SdkBaseModel):
    epics: Optional[Epics] = UNSET
    stories: Optional[Stories] = UNSET
    iterations: Optional[Iterations] = UNSET
    milestones: Optional[Milestones] = UNSET


class ApiV3SearchResponseDict(TypedDict):
    epics: NotRequired[EpicsDict]
    stories: NotRequired[StoriesDict]
    iterations: NotRequired[IterationsDict]
    milestones: NotRequired[MilestonesDict]
