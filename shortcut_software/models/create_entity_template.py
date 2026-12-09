from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .story_contents_with_file_ids_with_non_nullable_project_id import (
    StoryContentsWithFileIdsWithNonNullableProjectId,
    StoryContentsWithFileIdsWithNonNullableProjectIdDict,
)


class CreateEntityTemplate(SdkBaseModel):
    """Request parameters for creating an entirely new entity template."""

    name: str
    """The name of the new entity template"""

    author_id: Optional[UUID] = UNSET
    """The id of the user creating this template."""

    story_contents: StoryContentsWithFileIdsWithNonNullableProjectId


class CreateEntityTemplateDict(TypedDict):
    name: str
    author_id: NotRequired[UUID]
    story_contents: StoryContentsWithFileIdsWithNonNullableProjectIdDict
