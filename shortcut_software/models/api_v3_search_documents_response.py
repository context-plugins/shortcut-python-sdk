from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .doc_slim import DocSlim, DocSlimDict


class ApiV3SearchDocumentsResponse(SdkBaseModel):
    total: int
    """The total number of matches for the search query. The first 1000 matches can be paged through via the API."""

    data: list[DocSlim]
    """A list of document search results."""

    next: str | None
    """The URL path and query string for the next page of search results."""


class ApiV3SearchDocumentsResponseDict(TypedDict):
    total: int
    data: list[DocSlimDict]
    next: str | None
