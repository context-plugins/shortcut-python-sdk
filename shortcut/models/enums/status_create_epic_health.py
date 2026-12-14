from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateEpicHealth(str, Enum):
    """The health status of the Epic."""

    AT_RISK = "At Risk"
    ON_TRACK = "On Track"
    OFF_TRACK = "Off Track"
    NO_HEALTH = "No Health"

    __str__ = str.__str__


StatusCreateEpicHealthOrStr: TypeAlias = Annotated[
    StatusCreateEpicHealth | str, open_enum_validator(StatusCreateEpicHealth)
]
