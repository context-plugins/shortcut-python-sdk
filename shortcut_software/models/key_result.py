from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .current_observed_value import CurrentObservedValue, CurrentObservedValueDict
from .current_target_value import CurrentTargetValue, CurrentTargetValueDict
from .enums.type import TypeOrStr
from .initial_observed_value import InitialObservedValue, InitialObservedValueDict


class KeyResult(SdkBaseModel):
    id: UUID
    """The ID of the Key Result."""

    name: str
    """The name of the Key Result."""

    objective_id: int
    """The Objective to which this Key Result belongs."""

    type_: TypeOrStr = Field(alias="type")
    initial_observed_value: InitialObservedValue
    current_observed_value: CurrentObservedValue
    current_target_value: CurrentTargetValue
    progress: int
    """The integer percentage of progress toward completion of the Key Result."""


class KeyResultDict(TypedDict):
    id: UUID
    name: str
    objective_id: int
    type_: TypeOrStr
    initial_observed_value: InitialObservedValueDict
    current_observed_value: CurrentObservedValueDict
    current_target_value: CurrentTargetValueDict
    progress: int
