from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type4(str, Enum):
    """Either "backlog", "unstarted", "started", or "done"."""

    STARTED = "started"
    BACKLOG = "backlog"
    UNSTARTED = "unstarted"
    DONE = "done"

    __str__ = str.__str__


Type4OrStr: TypeAlias = Annotated[Type4 | str, open_enum_validator(Type4)]
