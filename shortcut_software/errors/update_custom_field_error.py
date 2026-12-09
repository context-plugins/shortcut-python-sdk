from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v3_custom_fields409_error_update_custom_field import ApiV3CustomFields409ErrorUpdateCustomField

UpdateCustomFieldErrorBody: TypeAlias = ApiV3CustomFields409ErrorUpdateCustomField | RawError


@dataclass(frozen=True, slots=True)
class _UpdateCustomFieldError:
    def map(self, status_code: int, content: bytes) -> UpdateCustomFieldErrorBody:
        match status_code:
            case 400 | 404 | 422:
                return RawError(status_code, content)
            case 409:
                return decode_json[ApiV3CustomFields409ErrorUpdateCustomField](content)
            case _:
                return RawError(status_code, content)


update_custom_field_error_mapper: Final[ErrorMapper[UpdateCustomFieldErrorBody]] = _UpdateCustomFieldError()
