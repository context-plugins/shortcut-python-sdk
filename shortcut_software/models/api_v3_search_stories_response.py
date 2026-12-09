from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .story_search_result import StorySearchResult, StorySearchResultDict


class ApiV3SearchStoriesResponse(SdkBaseModel):
    total: int
    """The total number of matches for the search query. The first 1000 matches can be paged through via the API."""

    data: list[StorySearchResult]
    """A list of search results."""

    next: str | None
    """The URL path and query string for the next page of search results."""


class ApiV3SearchStoriesResponseDict(TypedDict):
    total: int
    data: list[StorySearchResultDict]
    next: str | None
