from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SyncedItemVariantUiqajt(SdkBaseModel):
    external_id: str
    """The id used to reference an external entity."""

    url: str
    """The url to the external entity."""


class SyncedItemVariantUiqajtDict(TypedDict):
    external_id: str
    url: str
