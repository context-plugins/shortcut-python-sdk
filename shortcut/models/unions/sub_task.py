from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..create_sub_task_params import CreateSubTaskParams, CreateSubTaskParamsDict
from ..link_sub_task_params import LinkSubTaskParams, LinkSubTaskParamsDict

SubTask: TypeAlias = Annotated[LinkSubTaskParams | CreateSubTaskParams | Unknown, Field(union_mode="left_to_right")]

SubTaskDict: TypeAlias = LinkSubTaskParamsDict | CreateSubTaskParamsDict
