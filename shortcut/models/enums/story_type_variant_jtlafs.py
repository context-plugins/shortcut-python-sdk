from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StoryTypeVariantJtlafs(str, Enum):
    """The type of Story; either feature, bug, or chore."""

    FEATURE = "feature"
    CHORE = "chore"
    BUG = "bug"

    __str__ = str.__str__


StoryTypeVariantJtlafsOrStr: TypeAlias = Annotated[
    StoryTypeVariantJtlafs | str, open_enum_validator(StoryTypeVariantJtlafs)
]
