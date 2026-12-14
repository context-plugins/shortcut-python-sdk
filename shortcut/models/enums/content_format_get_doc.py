from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentFormatGetDoc(str, Enum):
    MARKDOWN = "markdown"
    HTML = "html"

    __str__ = str.__str__


ContentFormatGetDocOrStr: TypeAlias = Annotated[ContentFormatGetDoc | str, open_enum_validator(ContentFormatGetDoc)]
