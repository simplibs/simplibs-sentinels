from typing import Final
# Outers
from ..types import UnsetType


UNSET: Final = UnsetType()
"""
Sentinel representing a value that was not provided or has not been set.

`UNSET` is useful when `None` is itself a meaningful value and therefore
cannot also represent the absence of an argument.

For example:

```python
def connect(timeout: int | None | UnsetType = UNSET):
    if timeout is UNSET:
        timeout = get_default_timeout()
    elif timeout is None:
        timeout = 0
```

Here omission and an explicit `None` remain distinguishable.

`UNSET` should always be compared by identity using `is`.
"""


_DESIGN_NOTES = """
# UNSET — "Nobody Gave a Value"

## Purpose
`UNSET` stands for a parameter or a field that was not supplied. It keeps "not given" apart from an explicit `None`,
which is a value like any other.

## Which of the Four
`UNSET`, `MISSING`, `DEFAULT` and `EMPTY` answer four different questions. The table that tells which one to reach for
is in `docs/README_SENTINELS_CONSTANTS.md`, because it is the same text for all four.

## Notes
- `UNSET` is the single instance of `UnsetType`, made once here.
- `Final` says that the name is not meant to be assigned again.
"""
