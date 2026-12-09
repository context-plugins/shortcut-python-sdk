from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Identity(SdkBaseModel):
    """The Identity of the VCS user that authored the Commit."""

    entity_type: str
    """A string description of this resource."""

    name: str | None
    """This is your login in VCS."""

    type_: Any = Field(alias="type")


class IdentityDict(TypedDict):
    entity_type: str
    name: str | None
    type_: Any
