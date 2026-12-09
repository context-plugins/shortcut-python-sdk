from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SyncedItem(SdkBaseModel):
    """The synced item for the story."""

    external_id: str
    """The id used to reference an external entity."""

    url: str
    """The url to the external entity."""


class SyncedItemDict(TypedDict):
    external_id: str
    url: str
