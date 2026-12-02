# Inners
from .SentinelType import SentinelType


class DefaultType(SentinelType):
    """Type of `DEFAULT`: the singleton that stands for an explicit request for the default behaviour."""

    __slots__ = ()

    def __repr__(self) -> str:
        return "DEFAULT"


_DESIGN_NOTES = """
# DefaultType — The Type of `DEFAULT`

## Purpose
The type exists so that a signature can name it, for example `int | None | DefaultType`. Its one instance is `DEFAULT`,
made in `constants/DEFAULT.py`.

## Notes
- The only thing the type adds to `SentinelType` is `__repr__`, which gives the public name `DEFAULT`.
- `__slots__ = ()` keeps the instance without a `__dict__`, as in the base.
"""
