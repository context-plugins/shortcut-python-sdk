from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StoryTypeSearchStories(str, Enum):
    """The type of Stories that you want returned."""

    FEATURE = "feature"
    CHORE = "chore"
    BUG = "bug"

    __str__ = str.__str__


StoryTypeSearchStoriesOrStr: TypeAlias = Annotated[
    StoryTypeSearchStories | str, open_enum_validator(StoryTypeSearchStories)
]
