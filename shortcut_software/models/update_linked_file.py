from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type1 import Type1OrStr


class UpdateLinkedFile(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the file."""

    story_id: Optional[int] = UNSET
    """The ID of the linked story."""

    name: Optional[str] = UNSET
    """The name of the file."""

    thumbnail_url: Optional[str] = UNSET
    """The URL of the thumbnail, if the integration provided it."""

    type_: Optional[Type1OrStr] = Field(default=UNSET, alias="type")
    size: Optional[int] = UNSET
    """The filesize, if the integration provided it."""

    uploader_id: Optional[UUID] = UNSET
    """The UUID of the member that uploaded the file."""

    url: Optional[str] = UNSET
    """The URL of linked file."""


class UpdateLinkedFileDict(TypedDict):
    description: NotRequired[str]
    story_id: NotRequired[int]
    name: NotRequired[str]
    thumbnail_url: NotRequired[str]
    type_: NotRequired[Type1OrStr]
    size: NotRequired[int]
    uploader_id: NotRequired[UUID]
    url: NotRequired[str]
