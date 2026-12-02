# Inners
from .SentinelType import SentinelType


class MissingType(SentinelType):
    """Type of `MISSING`: the singleton that stands for an expected value that is absent."""

    __slots__ = ()

    def __repr__(self) -> str:
        return "MISSING"


_DESIGN_NOTES = """
# MissingType — The Type of `MISSING`

## Purpose
The type exists so that a signature can name it, for example `int | None | MissingType`. Its one instance is `MISSING`,
made in `constants/MISSING.py`.

## Notes
- The only thing the type adds to `SentinelType` is `__repr__`, which gives the public name `MISSING`.
- `__slots__ = ()` keeps the instance without a `__dict__`, as in the base.
"""
