from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type4 import Type4OrStr
from .unions.id import Id, IdDict


class HistoryReferenceWorkflowState(SdkBaseModel):
    """A references to a Story Workflow State."""

    id: Id
    """The ID of the entity referenced."""

    entity_type: str
    """The type of entity referenced."""

    type_: Type4OrStr = Field(alias="type")
    name: str
    """The name of the entity referenced."""


class HistoryReferenceWorkflowStateDict(TypedDict):
    id: IdDict
    entity_type: str
    type_: Type4OrStr
    name: str
