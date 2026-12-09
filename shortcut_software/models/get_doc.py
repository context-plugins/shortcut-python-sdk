from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_format import ContentFormatOrStr


class GetDoc(SdkBaseModel):
    content_format: Optional[ContentFormatOrStr] = UNSET


class GetDocDict(TypedDict):
    content_format: NotRequired[ContentFormatOrStr]
