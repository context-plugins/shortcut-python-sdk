from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.color_key import ColorKeyOrStr


class UpdateGroup(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of this Group."""

    archived: OptionalNullable[bool] = UNSET
    """Whether or not this Group is archived."""

    card_aging_mode: Optional[Any] = UNSET
    color: OptionalNullable[str] = UNSET
    """The color you wish to use for the Group in the system."""

    card_aging_threshold_days: OptionalNullable[int] = UNSET
    """The number of days an in-progress Story can go without activity before it is considered stale. Required when
    card_aging_mode is "immediate"; not allowed otherwise."""

    display_icon_id: OptionalNullable[UUID] = UNSET
    """The Icon id for the avatar of this Group."""

    mention_name: Optional[str] = UNSET
    """The mention name of this Group."""

    name: Optional[str] = UNSET
    """The name of this Group."""

    color_key: Optional[ColorKeyOrStr] = UNSET
    default_workflow_id: OptionalNullable[int] = UNSET
    """The ID of the default workflow for stories created in this group."""

    member_ids: Optional[list[UUID]] = UNSET
    """The Member ids to add to this Group."""

    workflow_ids: Optional[list[int]] = UNSET
    """The Workflow ids to add to the Group."""


class UpdateGroupDict(TypedDict):
    description: NotRequired[str]
    archived: NotRequired[bool | None]
    card_aging_mode: NotRequired[Any]
    color: NotRequired[str | None]
    card_aging_threshold_days: NotRequired[int | None]
    display_icon_id: NotRequired[UUID | None]
    mention_name: NotRequired[str]
    name: NotRequired[str]
    color_key: NotRequired[ColorKeyOrStr]
    default_workflow_id: NotRequired[int | None]
    member_ids: NotRequired[list[UUID]]
    workflow_ids: NotRequired[list[int]]
