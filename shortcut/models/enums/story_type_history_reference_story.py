from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StoryTypeHistoryReferenceStory(str, Enum):
    """If the referenced entity is a Story, either "bug", "chore", or "feature"."""

    FEATURE = "feature"
    CHORE = "chore"
    BUG = "bug"

    __str__ = str.__str__


StoryTypeHistoryReferenceStoryOrStr: TypeAlias = Annotated[
    StoryTypeHistoryReferenceStory | str, open_enum_validator(StoryTypeHistoryReferenceStory)
]
