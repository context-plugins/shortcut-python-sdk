from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisabledFeatureError(SdkBaseModel):
    feature_tag: str
    """The feature that is disabled"""

    message: str
    """The message explaining the error"""


class DisabledFeatureErrorDict(TypedDict):
    feature_tag: str
    message: str
