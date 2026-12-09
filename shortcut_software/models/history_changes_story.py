from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .archived import Archived, ArchivedDict
from .blocked import Blocked, BlockedDict
from .blocker import Blocker, BlockerDict
from .branch_ids import BranchIds, BranchIdsDict
from .commit_ids import CommitIds, CommitIdsDict
from .completed import Completed, CompletedDict
from .custom_field_value_ids import CustomFieldValueIds, CustomFieldValueIdsDict
from .deadline import Deadline, DeadlineDict
from .description import Description, DescriptionDict
from .epic_id import EpicId, EpicIdDict
from .estimate import Estimate, EstimateDict
from .follower_ids import FollowerIds, FollowerIdsDict
from .group_id import GroupId, GroupIdDict
from .iteration_id import IterationId, IterationIdDict
from .label_ids import LabelIds, LabelIdsDict
from .mention_ids import MentionIds, MentionIdsDict
from .name import Name, NameDict
from .object_story_link_ids import ObjectStoryLinkIds, ObjectStoryLinkIdsDict
from .owner_ids import OwnerIds, OwnerIdsDict
from .parent_story_id import ParentStoryId, ParentStoryIdDict
from .project_id import ProjectId, ProjectIdDict
from .requested_by_id import RequestedById, RequestedByIdDict
from .started import Started, StartedDict
from .story_type_with_old import StoryTypeWithOld, StoryTypeWithOldDict
from .subject_story_link_ids import SubjectStoryLinkIds, SubjectStoryLinkIdsDict
from .task_ids import TaskIds, TaskIdsDict
from .workflow_state_id import WorkflowStateId, WorkflowStateIdDict


class HistoryChangesStory(SdkBaseModel):
    """The changes that have occurred as a result of the action."""

    description: Optional[Description] = UNSET
    archived: Optional[Archived] = UNSET
    started: Optional[Started] = UNSET
    task_ids: Optional[TaskIds] = UNSET
    mention_ids: Optional[MentionIds] = UNSET
    story_type: Optional[StoryTypeWithOld] = UNSET
    name: Optional[Name] = UNSET
    completed: Optional[Completed] = UNSET
    blocker: Optional[Blocker] = UNSET
    epic_id: Optional[EpicId] = UNSET
    branch_ids: Optional[BranchIds] = UNSET
    commit_ids: Optional[CommitIds] = UNSET
    requested_by_id: Optional[RequestedById] = UNSET
    iteration_id: Optional[IterationId] = UNSET
    label_ids: Optional[LabelIds] = UNSET
    group_id: Optional[GroupId] = UNSET
    workflow_state_id: Optional[WorkflowStateId] = UNSET
    object_story_link_ids: Optional[ObjectStoryLinkIds] = UNSET
    follower_ids: Optional[FollowerIds] = UNSET
    owner_ids: Optional[OwnerIds] = UNSET
    custom_field_value_ids: Optional[CustomFieldValueIds] = UNSET
    parent_story_id: Optional[ParentStoryId] = UNSET
    estimate: Optional[Estimate] = UNSET
    subject_story_link_ids: Optional[SubjectStoryLinkIds] = UNSET
    blocked: Optional[Blocked] = UNSET
    project_id: Optional[ProjectId] = UNSET
    deadline: Optional[Deadline] = UNSET


class HistoryChangesStoryDict(TypedDict):
    description: NotRequired[DescriptionDict]
    archived: NotRequired[ArchivedDict]
    started: NotRequired[StartedDict]
    task_ids: NotRequired[TaskIdsDict]
    mention_ids: NotRequired[MentionIdsDict]
    story_type: NotRequired[StoryTypeWithOldDict]
    name: NotRequired[NameDict]
    completed: NotRequired[CompletedDict]
    blocker: NotRequired[BlockerDict]
    epic_id: NotRequired[EpicIdDict]
    branch_ids: NotRequired[BranchIdsDict]
    commit_ids: NotRequired[CommitIdsDict]
    requested_by_id: NotRequired[RequestedByIdDict]
    iteration_id: NotRequired[IterationIdDict]
    label_ids: NotRequired[LabelIdsDict]
    group_id: NotRequired[GroupIdDict]
    workflow_state_id: NotRequired[WorkflowStateIdDict]
    object_story_link_ids: NotRequired[ObjectStoryLinkIdsDict]
    follower_ids: NotRequired[FollowerIdsDict]
    owner_ids: NotRequired[OwnerIdsDict]
    custom_field_value_ids: NotRequired[CustomFieldValueIdsDict]
    parent_story_id: NotRequired[ParentStoryIdDict]
    estimate: NotRequired[EstimateDict]
    subject_story_link_ids: NotRequired[SubjectStoryLinkIdsDict]
    blocked: NotRequired[BlockedDict]
    project_id: NotRequired[ProjectIdDict]
    deadline: NotRequired[DeadlineDict]
