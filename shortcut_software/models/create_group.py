from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.color_key import ColorKeyOrStr


class CreateGroup(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the Group."""

    card_aging_mode: Optional[Any] = UNSET
    color: Optional[str] = UNSET
    """The color you wish to use for the Group in the system."""

    card_aging_threshold_days: OptionalNullable[int] = UNSET
    """The number of days an in-progress Story can go without activity before it is considered stale. Required when
    card_aging_mode is "immediate"; not allowed otherwise."""

    display_icon_id: Optional[UUID] = UNSET
    """The Icon id for the avatar of this Group."""

    mention_name: str
    """The mention name of this Group."""

    name: str
    """The name of this Group."""

    color_key: Optional[ColorKeyOrStr] = UNSET
    member_ids: Optional[list[UUID]] = UNSET
    """The Member ids to add to this Group."""

    workflow_ids: Optional[list[int]] = UNSET
    """The Workflow ids to add to the Group."""


class CreateGroupDict(TypedDict):
    description: NotRequired[str]
    card_aging_mode: NotRequired[Any]
    color: NotRequired[str]
    card_aging_threshold_days: NotRequired[int | None]
    display_icon_id: NotRequired[UUID]
    mention_name: str
    name: str
    color_key: NotRequired[ColorKeyOrStr]
    member_ids: NotRequired[list[UUID]]
    workflow_ids: NotRequired[list[int]]
