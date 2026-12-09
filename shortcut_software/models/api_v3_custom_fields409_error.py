from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiV3CustomFields409Error(SdkBaseModel):
    error: Literal["data-conflict-error"] = "data-conflict-error"
    message: str
    """An explanatory message: "The update failed due to a data conflict. Please refresh and try again."
    """


class ApiV3CustomFields409ErrorDict(TypedDict):
    error: Literal["data-conflict-error"]
    message: str
