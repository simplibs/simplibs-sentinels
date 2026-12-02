from typing import Final
# Outers
from ..types import MissingType


MISSING: Final = MissingType()
"""
Sentinel representing a value that was expected but is absent.

`MISSING` is useful when the absence of a value needs to be distinguished
from a value that is explicitly present as `None`.

For example:

```python
value = data.get("name", MISSING)

if value is MISSING:
    ...
elif value is None:
    ...
```

The first case means that the expected key is absent.
The second means that the key exists and its value is explicitly `None`.

`MISSING` should always be compared by identity using `is`.
"""


_DESIGN_NOTES = """
# MISSING — "The Expected Thing Is Not There"

## Purpose
`MISSING` stands for a value that was expected in some input and is absent from it. A lookup such as
`data.get("name", MISSING)` can then tell an absent key from a key that holds `None`.

## Which of the Four
`MISSING` describes the input, `UNSET` describes an argument. The table that tells which one to reach for is in
`docs/README_SENTINELS_CONSTANTS.md`.

## Notes
- `MISSING` is the single instance of `MissingType`, made once here.
- `Final` says that the name is not meant to be assigned again.
"""
