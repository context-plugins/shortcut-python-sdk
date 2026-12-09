from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .story_contents_with_file_ids import StoryContentsWithFileIds, StoryContentsWithFileIdsDict


class ApiV3EntityTemplatesRequestUpdateEntityTemplate(SdkBaseModel):
    name: Optional[str] = UNSET
    """The updated template name."""

    story_contents: Optional[StoryContentsWithFileIds] = UNSET


class ApiV3EntityTemplatesRequestUpdateEntityTemplateDict(TypedDict):
    name: NotRequired[str]
    story_contents: NotRequired[StoryContentsWithFileIdsDict]
