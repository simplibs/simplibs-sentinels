from inspect import Parameter as _Parameter
from typing import Final


EMPTY: Final = _Parameter.empty
"""
Sentinel representing the absence of a value.

`EMPTY` is the canonical empty sentinel adopted from Python's `inspect`
module.

It is used when an inspectable object has no associated value, such as a
parameter without a default value or without an annotation.

For example:

```python
import inspect

parameter = inspect.signature(func).parameters["value"]

if parameter.default is EMPTY:
    ...
```

`EMPTY` should be compared by identity using `is`.

The object is shared with `inspect`:

```python
EMPTY is inspect.Parameter.empty
EMPTY is inspect.Signature.empty
```

This means `simplibs.sentinels.EMPTY` does not create a second empty
sentinel. It exposes the existing Python sentinel under the common
`simplibs.sentinels` vocabulary.
"""


_DESIGN_NOTES = """
# EMPTY — "There Is No Value Here"

## Purpose
`EMPTY` stands for the absence of an associated value, such as a parameter without a default. It is the object that
Python's `inspect` module already uses for that, `inspect.Parameter.empty`, adopted as it is.

## Why It Is Adopted
A type of its own would make a second object with the same meaning, and `inspect.signature` would still report the
first one. One shared identity means that `parameter.default is EMPTY` works on what `inspect` returns.

```text
EMPTY is inspect.Parameter.empty   -> True
EMPTY is inspect.Signature.empty   -> True
```

## Notes
- `EMPTY` is not a `SentinelType` and has no `EmptyType`; it keeps the behaviour of the `inspect` object, which is
  truthy, unlike the three sentinels that simplibs owns.
- Always compare it with `is`.
- The name `_Parameter` is private so that only `EMPTY` leaves the file.
"""
