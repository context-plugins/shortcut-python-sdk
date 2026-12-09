from __future__ import annotations

from typing import Annotated, TypeAlias
from uuid import UUID

from pydantic import Field

from ...core import Unknown

Id: TypeAlias = Annotated[UUID | int | Unknown, Field(union_mode="left_to_right")]
"""The ID of the entity referenced."""

IdDict: TypeAlias = UUID | int
