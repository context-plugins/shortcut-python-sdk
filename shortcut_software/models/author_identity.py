from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuthorIdentity(SdkBaseModel):
    entity_type: str
    """A string description of this resource."""

    name: str | None
    """This is your login in VCS."""

    type_: Any = Field(alias="type")


class AuthorIdentityDict(TypedDict):
    entity_type: str
    name: str | None
    type_: Any
