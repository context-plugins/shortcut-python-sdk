from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_search400_error_search import ApiV3Search400ErrorSearch

SearchErrorBody: TypeAlias = ApiV3Search400ErrorSearch | RawError


@dataclass(frozen=True, slots=True)
class _SearchError:
    def map(self, status_code: int, content: bytes) -> SearchErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV3Search400ErrorSearch](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_error_mapper: Final[ErrorMapper[SearchErrorBody]] = _SearchError()
