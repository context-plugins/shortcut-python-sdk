from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .object_id import ObjectId, ObjectIdDict
from .subject_id import SubjectId, SubjectIdDict
from .verb_with_old import VerbWithOld, VerbWithOldDict


class HistoryChangesStoryLink(SdkBaseModel):
    """The changes that have occurred as a result of the action."""

    verb: Optional[VerbWithOld] = UNSET
    object_id: Optional[ObjectId] = UNSET
    subject_id: Optional[SubjectId] = UNSET


class HistoryChangesStoryLinkDict(TypedDict):
    verb: NotRequired[VerbWithOldDict]
    object_id: NotRequired[ObjectIdDict]
    subject_id: NotRequired[SubjectIdDict]
