from .UNSET import UNSET
from .MISSING import MISSING
from .DEFAULT import DEFAULT
from .EMPTY import EMPTY


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The four sentinels themselves: three that simplibs owns and one that it adopts from `inspect`.

## Internal Components Registry

| Component | Type     | Description                                                          |
| :-------- | :------- | :------------------------------------------------------------------- |
| `UNSET`   | Constant | A value was not supplied or has not been set (`UnsetType`).          |
| `MISSING` | Constant | An expected value is absent from the input (`MissingType`).          |
| `DEFAULT` | Constant | The default behaviour was explicitly requested (`DefaultType`).      |
| `EMPTY`   | Constant | There is no associated value; the existing `inspect.Parameter.empty`. |

## Layering & Design
- Every file builds its instance from a class of `types/`, except `EMPTY`, which has no class of its own.
"""
