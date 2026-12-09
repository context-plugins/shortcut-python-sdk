from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .changes_history_action_story_link_update import (
    ChangesHistoryActionStoryLinkUpdate,
    ChangesHistoryActionStoryLinkUpdateDict,
)
from .enums.verb1 import Verb1OrStr


class HistoryActionStoryLinkUpdate(SdkBaseModel):
    """An action representing a Story Link being updated."""

    id: int
    """The ID of the entity referenced."""

    entity_type: str
    """The type of entity referenced."""

    action: Literal["update"] = "update"
    """The action of the entity referenced."""

    verb: Verb1OrStr
    subject_id: int
    """The Story ID of the subject Story."""

    object_id: int
    """The Story ID of the object Story."""

    changes: ChangesHistoryActionStoryLinkUpdate


class HistoryActionStoryLinkUpdateDict(TypedDict):
    id: int
    entity_type: str
    action: Literal["update"]
    verb: Verb1OrStr
    subject_id: int
    object_id: int
    changes: ChangesHistoryActionStoryLinkUpdateDict
