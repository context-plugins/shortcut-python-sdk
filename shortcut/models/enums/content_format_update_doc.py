from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentFormatUpdateDoc(str, Enum):
    """Format of content. For input: specifies format of provided content (defaults to 'html'). For output: controls
    response format - 'markdown' (default) or 'html' to include HTML content."""

    MARKDOWN = "markdown"
    HTML = "html"

    __str__ = str.__str__


ContentFormatUpdateDocOrStr: TypeAlias = Annotated[
    ContentFormatUpdateDoc | str, open_enum_validator(ContentFormatUpdateDoc)
]
