from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.verb import VerbOrStr


class CreateStoryLink(SdkBaseModel):
    verb: VerbOrStr
    subject_id: int
    """The ID of the subject Story."""

    object_id: int
    """The ID of the object Story."""


class CreateStoryLinkDict(TypedDict):
    verb: VerbOrStr
    subject_id: int
    object_id: int
