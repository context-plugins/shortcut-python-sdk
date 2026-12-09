from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EpicAssociatedGroup(SdkBaseModel):
    group_id: UUID
    """The Group ID of the associated group."""

    associated_stories_count: Optional[int] = UNSET
    """The number of stories this Group owns in the Epic."""


class EpicAssociatedGroupDict(TypedDict):
    group_id: UUID
    associated_stories_count: NotRequired[int]
