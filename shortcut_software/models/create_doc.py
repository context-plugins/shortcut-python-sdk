from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_format1 import ContentFormat1OrStr


class CreateDoc(SdkBaseModel):
    title: str
    """The title for the new document."""

    content: str
    """The content for the new document."""

    content_format: Optional[ContentFormat1OrStr] = UNSET


class CreateDocDict(TypedDict):
    title: str
    content: str
    content_format: NotRequired[ContentFormat1OrStr]
