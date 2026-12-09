from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DetailVariantZatlyh(str, Enum):
    """The amount of detail included in each result item.
       "full" will include all descriptions and comments and more fields on
       related items such as pull requests, branches and tasks.
       "slim" omits larger fulltext fields such as descriptions and comments
       and only references related items by id.
       The default is "full"."""

    FULL = "full"
    SLIM = "slim"

    __str__ = str.__str__


DetailVariantZatlyhOrStr: TypeAlias = Annotated[DetailVariantZatlyh | str, open_enum_validator(DetailVariantZatlyh)]
