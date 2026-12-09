from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verb import VerbOrStr


class UpdateStoryLink(SdkBaseModel):
    verb: Optional[VerbOrStr] = UNSET
    subject_id: Optional[int] = UNSET
    """The ID of the subject Story."""

    object_id: Optional[int] = UNSET
    """The ID of the object Story."""


class UpdateStoryLinkDict(TypedDict):
    verb: NotRequired[VerbOrStr]
    subject_id: NotRequired[int]
    object_id: NotRequired[int]
