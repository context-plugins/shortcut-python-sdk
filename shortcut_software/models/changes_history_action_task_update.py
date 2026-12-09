from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .complete import Complete, CompleteDict
from .description import Description, DescriptionDict
from .mention_ids import MentionIds, MentionIdsDict
from .owner_ids import OwnerIds, OwnerIdsDict


class ChangesHistoryActionTaskUpdate(SdkBaseModel):
    complete: Optional[Complete] = UNSET
    description: Optional[Description] = UNSET
    mention_ids: Optional[MentionIds] = UNSET
    owner_ids: Optional[OwnerIds] = UNSET


class ChangesHistoryActionTaskUpdateDict(TypedDict):
    complete: NotRequired[CompleteDict]
    description: NotRequired[DescriptionDict]
    mention_ids: NotRequired[MentionIdsDict]
    owner_ids: NotRequired[OwnerIdsDict]
