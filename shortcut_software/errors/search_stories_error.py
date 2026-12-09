from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_search_stories400_error_search_stories import ApiV3SearchStories400ErrorSearchStories

SearchStoriesErrorBody: TypeAlias = ApiV3SearchStories400ErrorSearchStories | RawError


@dataclass(frozen=True, slots=True)
class _SearchStoriesError:
    def map(self, status_code: int, content: bytes) -> SearchStoriesErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV3SearchStories400ErrorSearchStories](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_stories_error_mapper: Final[ErrorMapper[SearchStoriesErrorBody]] = _SearchStoriesError()
