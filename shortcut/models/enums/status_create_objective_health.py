from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateObjectiveHealth(str, Enum):
    """The health status of the Objective."""

    AT_RISK = "At Risk"
    ON_TRACK = "On Track"
    OFF_TRACK = "Off Track"
    NO_HEALTH = "No Health"

    __str__ = str.__str__


StatusCreateObjectiveHealthOrStr: TypeAlias = Annotated[
    StatusCreateObjectiveHealth | str, open_enum_validator(StatusCreateObjectiveHealth)
]
