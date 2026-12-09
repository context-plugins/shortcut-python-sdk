from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1(str, Enum):
    """The integration type of the file (e.g. google, dropbox, box)."""

    GOOGLE = "google"
    URL = "url"
    DROPBOX = "dropbox"
    BOX = "box"
    ONEDRIVE = "onedrive"

    __str__ = str.__str__


Type1OrStr: TypeAlias = Annotated[Type1 | str, open_enum_validator(Type1)]
