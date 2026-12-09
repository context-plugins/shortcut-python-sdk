from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGenericIntegration(SdkBaseModel):
    webhook_url: str
    secret: Optional[str] = UNSET


class CreateGenericIntegrationDict(TypedDict):
    webhook_url: str
    secret: NotRequired[str]
