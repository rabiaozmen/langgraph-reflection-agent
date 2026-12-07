
from typing import TypedDict


class ReflectionState(TypedDict):
    input: str
    draft: str
    critique: str
    revision_number: int
    is_satisfactory: bool
