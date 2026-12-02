from .SentinelType import SentinelType
from .UnsetType import UnsetType
from .MissingType import MissingType
from .DefaultType import DefaultType


_DESIGN_NOTES = """
# Types Sub-Package

## Purpose
The base class of the sentinels that simplibs owns, and the three types that signatures name.

## Internal Components Registry

| Component      | Type  | Description                                                                     |
| :------------- | :---- | :------------------------------------------------------------------------------ |
| `SentinelType` | Class | The base: one instance per class, falsy, the same object after copy and pickle. |
| `UnsetType`    | Class | The type of `UNSET`.                                                            |
| `MissingType`  | Class | The type of `MISSING`.                                                          |
| `DefaultType`  | Class | The type of `DEFAULT`.                                                          |

## Layering & Design
- `types/` looks at nothing else in the package; `constants/` builds its instances from these classes.
"""
