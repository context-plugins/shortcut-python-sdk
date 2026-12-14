from __future__ import annotations

from typing import Annotated, TypeAlias
from uuid import UUID

from pydantic import Field

from ...core import Unknown

PrimaryId: TypeAlias = Annotated[UUID | int | Unknown, Field(union_mode="left_to_right")]
"""The ID of the primary entity that has changed, if applicable."""

PrimaryIdDict: TypeAlias = UUID | int
