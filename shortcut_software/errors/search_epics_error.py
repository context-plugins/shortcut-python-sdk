from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_search_epics400_error_search_epics import ApiV3SearchEpics400ErrorSearchEpics

SearchEpicsErrorBody: TypeAlias = ApiV3SearchEpics400ErrorSearchEpics | RawError


@dataclass(frozen=True, slots=True)
class _SearchEpicsError:
    def map(self, status_code: int, content: bytes) -> SearchEpicsErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV3SearchEpics400ErrorSearchEpics](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_epics_error_mapper: Final[ErrorMapper[SearchEpicsErrorBody]] = _SearchEpicsError()
