from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state1 import State1OrStr
from .profile_variant_dznijs import ProfileVariantDznijs, ProfileVariantDznijsDict


class Member(SdkBaseModel):
    """Details about an individual user within the Workspace."""

    role: str
    """The Member's role in the Workspace."""

    entity_type: str
    """A string description of this resource."""

    disabled: bool
    """True/false boolean indicating whether the Member has been disabled within the Workspace."""

    global_id: str
    state: State1OrStr
    updated_at: RFC3339DateTime | None
    """The time/date the Member was last updated."""

    created_without_invite: bool
    """Whether this member was created as a placeholder entity."""

    group_ids: list[UUID]
    """The Member's group ids"""

    id: UUID
    """The Member's ID in Shortcut."""

    installation_id: Optional[UUID] = UNSET
    """Only set for agents. The installation id associated with this agent."""

    profile: ProfileVariantDznijs
    created_at: RFC3339DateTime | None
    """The time/date the Member was created."""

    replaced_by: Optional[UUID] = UNSET
    """The id of the member that replaces this one when merged."""


class MemberDict(TypedDict):
    role: str
    entity_type: str
    disabled: bool
    global_id: str
    state: State1OrStr
    updated_at: RFC3339DateTime | None
    created_without_invite: bool
    group_ids: list[UUID]
    id: UUID
    installation_id: NotRequired[UUID]
    profile: ProfileVariantDznijsDict
    created_at: RFC3339DateTime | None
    replaced_by: NotRequired[UUID]
