from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateStoryComment(SdkBaseModel):
    text: str
    """The updated comment text."""


class UpdateStoryCommentDict(TypedDict):
    text: str
