from .types import (
    SentinelType,
    UnsetType,
    MissingType,
    DefaultType,
)
from .constants import (
    UNSET,
    MISSING,
    DEFAULT,
    EMPTY,
)

__all__ = [
    # types — the base class and the types that signatures name
    "SentinelType",
    "UnsetType",
    "MissingType",
    "DefaultType",
    # constants — the sentinels themselves
    "UNSET",
    "MISSING",
    "DEFAULT",
    "EMPTY",
]


_DESIGN_NOTES = """
# simplibs-sentinels — Package Root

## Purpose
Four shared sentinel values that keep "not given", "not found", "use the default" and "nothing there" apart from `None`.

## What the Root Exports
Everything public: the four sentinels (`UNSET`, `MISSING`, `DEFAULT`, `EMPTY`), the three types that signatures name
(`UnsetType`, `MissingType`, `DefaultType`) and the base `SentinelType` for anyone who writes a sentinel of their own.

## What the Root Deliberately Does NOT Export
Nothing that the library has is kept back. `EmptyType` does not exist: `EMPTY` is the object of `inspect`, adopted as
it is, and has no type of ours.

## `__all__`
Defined here only; the sub-packages `types/` and `constants/` re-import and have none.

## Internal Components Registry

| Component    | Type        | Description                                                        |
| :----------- | :---------- | :----------------------------------------------------------------- |
| `types/`     | Sub-package | The base class and the three types that signatures name.          |
| `constants/` | Sub-package | The four sentinels; each is built from a class of `types/`.       |
| `py.typed`   | Marker      | The package ships its type information.                           |

## Layering & Design
- Layers that only look left: `types` ← `constants`.
"""
