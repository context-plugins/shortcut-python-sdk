from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .initial_observed_value import InitialObservedValue, InitialObservedValueDict
from .observed_value import ObservedValue, ObservedValueDict
from .target_value import TargetValue, TargetValueDict


class UpdateKeyResult(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the Key Result."""

    initial_observed_value: Optional[InitialObservedValue] = UNSET
    observed_value: Optional[ObservedValue] = UNSET
    target_value: Optional[TargetValue] = UNSET


class UpdateKeyResultDict(TypedDict):
    name: NotRequired[str]
    initial_observed_value: NotRequired[InitialObservedValueDict]
    observed_value: NotRequired[ObservedValueDict]
    target_value: NotRequired[TargetValueDict]
