from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnprocessableError(SdkBaseModel):
    message: str


class UnprocessableErrorDict(TypedDict):
    message: str
