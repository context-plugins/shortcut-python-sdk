from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteStories(SdkBaseModel):
    story_ids: list[int]
    """An array of IDs of Stories to delete."""


class DeleteStoriesDict(TypedDict):
    story_ids: list[int]
