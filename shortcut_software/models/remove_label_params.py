from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveLabelParams(SdkBaseModel):
    """Request parameters for removing a Label from a Shortcut Story."""

    name: str
    """The name of the new Label to remove."""


class RemoveLabelParamsDict(TypedDict):
    name: str
