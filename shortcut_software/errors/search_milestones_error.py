from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_search_milestones400_error_search_milestones import ApiV3SearchMilestones400ErrorSearchMilestones

SearchMilestonesErrorBody: TypeAlias = ApiV3SearchMilestones400ErrorSearchMilestones | RawError


@dataclass(frozen=True, slots=True)
class _SearchMilestonesError:
    def map(self, status_code: int, content: bytes) -> SearchMilestonesErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV3SearchMilestones400ErrorSearchMilestones](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_milestones_error_mapper: Final[ErrorMapper[SearchMilestonesErrorBody]] = _SearchMilestonesError()
