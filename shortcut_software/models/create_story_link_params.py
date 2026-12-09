from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verb import VerbOrStr


class CreateStoryLinkParams(SdkBaseModel):
    """Request parameters for creating a Story Link within a Story."""

    subject_id: Optional[int] = UNSET
    """The unique ID of the Story defined as subject."""

    verb: VerbOrStr
    object_id: Optional[int] = UNSET
    """The unique ID of the Story defined as object."""


class CreateStoryLinkParamsDict(TypedDict):
    subject_id: NotRequired[int]
    verb: VerbOrStr
    object_id: NotRequired[int]
