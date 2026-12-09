from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .story_contents_with_file_ids import StoryContentsWithFileIds, StoryContentsWithFileIdsDict


class UpdateEntityTemplate(SdkBaseModel):
    """Request parameters for changing either a template's name or any of
      the attributes it is designed to pre-populate."""

    name: Optional[str] = UNSET
    """The updated template name."""

    story_contents: Optional[StoryContentsWithFileIds] = UNSET


class UpdateEntityTemplateDict(TypedDict):
    name: NotRequired[str]
    story_contents: NotRequired[StoryContentsWithFileIdsDict]
