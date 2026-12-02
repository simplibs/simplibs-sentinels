from typing import Final
# Outers
from ..types import DefaultType


DEFAULT: Final = DefaultType()
"""
Sentinel representing an explicit request for default behaviour.

`DEFAULT` is used when a caller wants to distinguish an explicit request
for the normal/default behaviour from simply not providing a value.

For example:

```python
def render(color: str | DefaultType = DEFAULT):
    if color is DEFAULT:
        color = theme.primary_color
```

The distinction is particularly useful when the default value is resolved
dynamically at runtime rather than being a fixed function default.

Use `UNSET` when the caller did not provide a value.
Use `DEFAULT` when the caller explicitly requests the default behaviour.

Always test the sentinel by identity:

```python
value is DEFAULT
```
"""


_DESIGN_NOTES = """
# DEFAULT — "Use the Normal Behaviour"

## Purpose
`DEFAULT` is a request, not an absence: the caller says that the usual behaviour is wanted, which is different from
saying nothing. It fits a default that is worked out when the call runs and cannot be written in the signature.

## Which of the Four
`UNSET` means that nothing was supplied, `DEFAULT` that the default was asked for. The table that tells which one to
reach for is in `docs/README_SENTINELS_CONSTANTS.md`.

## Notes
- `DEFAULT` is the single instance of `DefaultType`, made once here.
- `Final` says that the name is not meant to be assigned again.
"""
