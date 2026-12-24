"""Field types that take only what the JSON Schema takes, where Pydantic alone would convert text and booleans."""

from typing import Annotated
from typing import Any

from pydantic import BeforeValidator
from pydantic import Strict


def _numeric(value: Any) -> Any:
    if isinstance(value, bool | str | bytes):
        raise ValueError("must be a number, not text or true/false")
    return value


Number = Annotated[float, BeforeValidator(_numeric)]
WholeNumber = Annotated[int, BeforeValidator(_numeric)]
"""A count. 8.0 is one too; 7.5 is not."""
YesNo = Annotated[bool, Strict()]
