from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ApiV3StoryLinksResponse(SdkBaseModel):
    entity_type: str
    """A string description of this resource."""

    id: int
    """The unique identifier of the Story Link."""

    subject_id: int
    """The ID of the subject Story."""

    subject_workflow_state_id: int
    """The workflow state of the "subject" story."""

    verb: str
    """How the subject Story acts on the object Story. This can be "blocks", "duplicates", or "relates to"."""

    object_id: int
    """The ID of the object Story."""

    created_at: RFC3339DateTime
    """The time/date when the Story Link was created."""

    updated_at: RFC3339DateTime
    """The time/date when the Story Link was last updated."""


class ApiV3StoryLinksResponseDict(TypedDict):
    entity_type: str
    id: int
    subject_id: int
    subject_workflow_state_id: int
    verb: str
    object_id: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
