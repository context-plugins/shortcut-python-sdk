from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_format2 import ContentFormat2OrStr


class UpdateDoc(SdkBaseModel):
    title: Optional[str] = UNSET
    """The new title for the document"""

    content: Optional[str] = UNSET
    """The new content for the document."""

    content_format: Optional[ContentFormat2OrStr] = UNSET


class UpdateDocDict(TypedDict):
    title: NotRequired[str]
    content: NotRequired[str]
    content_format: NotRequired[ContentFormat2OrStr]
