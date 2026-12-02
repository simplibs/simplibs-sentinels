# Inners
from .SentinelType import SentinelType


class UnsetType(SentinelType):
    """Type of `UNSET`: the singleton that stands for a value that was not provided."""

    __slots__ = ()

    def __repr__(self) -> str:
        return "UNSET"


_DESIGN_NOTES = """
# UnsetType — The Type of `UNSET`

## Purpose
The type exists so that a signature can name it, for example `int | None | UnsetType`. Its one instance is `UNSET`,
made in `constants/UNSET.py`.

## Notes
- The only thing the type adds to `SentinelType` is `__repr__`, which gives the public name `UNSET`.
- `__slots__ = ()` keeps the instance without a `__dict__`, as in the base.
"""
