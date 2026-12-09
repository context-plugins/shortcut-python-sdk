from __future__ import annotations

from uuid import UUID

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MemberInfoOrganization2(SdkBaseModel):
    id: UUID


class MemberInfoOrganization2Dict(TypedDict):
    id: UUID
