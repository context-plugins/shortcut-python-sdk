from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeIdentity(str, Enum):
    """The service this Identity is for."""

    SLACK = "slack"
    GITHUB = "github"
    GITLAB = "gitlab"
    BITBUCKET = "bitbucket"

    __str__ = str.__str__


TypeIdentityOrStr: TypeAlias = Annotated[TypeIdentity | str, open_enum_validator(TypeIdentity)]
