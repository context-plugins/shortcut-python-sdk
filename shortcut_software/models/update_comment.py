from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateComment(SdkBaseModel):
    text: str
    """The updated comment text."""


class UpdateCommentDict(TypedDict):
    text: str
