from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_search_documents400_error_search_documents import ApiV3SearchDocuments400ErrorSearchDocuments
from ..models.disabled_feature_error import DisabledFeatureError

SearchDocumentsErrorBody: TypeAlias = ApiV3SearchDocuments400ErrorSearchDocuments | DisabledFeatureError | RawError


@dataclass(frozen=True, slots=True)
class _SearchDocumentsError:
    def map(self, status_code: int, content: bytes) -> SearchDocumentsErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV3SearchDocuments400ErrorSearchDocuments](content)
            case 403:
                return decode_json[DisabledFeatureError](content)
            case 404 | 422:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


search_documents_error_mapper: Final[ErrorMapper[SearchDocumentsErrorBody]] = _SearchDocumentsError()
