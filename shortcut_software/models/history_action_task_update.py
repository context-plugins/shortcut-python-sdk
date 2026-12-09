from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .changes_history_action_task_update import ChangesHistoryActionTaskUpdate, ChangesHistoryActionTaskUpdateDict


class HistoryActionTaskUpdate(SdkBaseModel):
    """An action representing a Task being updated."""

    id: int
    """The ID of the entity referenced."""

    entity_type: str
    """The type of entity referenced."""

    action: Literal["update"] = "update"
    """The action of the entity referenced."""

    changes: ChangesHistoryActionTaskUpdate
    complete: Optional[bool] = UNSET
    """Whether or not the Task is complete."""

    description: str
    """The description of the Task."""

    story_id: int
    """The Story ID that contains the Task."""


class HistoryActionTaskUpdateDict(TypedDict):
    id: int
    entity_type: str
    action: Literal["update"]
    changes: ChangesHistoryActionTaskUpdateDict
    complete: NotRequired[bool]
    description: str
    story_id: int
