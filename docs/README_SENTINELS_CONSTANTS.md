# 🔖 `sentinels/constants` — The Four Sentinels

The constants are the sentinels themselves: three that simplibs owns (`UNSET`, `MISSING`, `DEFAULT`) and one that it adopts from
`inspect` (`EMPTY`). Each is a `Final` name, imported from the root of the package.

```python
from simplibs.sentinels import UNSET, MISSING

{"a": 1}.get("b", MISSING) is MISSING    # -> True
UNSET is MISSING                         # -> False
```

Every sentinel is checked with `is`, and every one stands for a state that `None` cannot tell apart from a value.

| You want to …                                                      | Use       |
|--------------------------------------------------------------------|-----------|
| know that an argument was not passed                               | `UNSET`   |
| know that a key or a field is absent from the input                | `MISSING` |
| let the caller ask for the normal behaviour on purpose             | `DEFAULT` |
| know that a parameter has no default or no annotation (`inspect`)  | `EMPTY`   |

## A note on the four questions

The four sentinels are four different questions, and they overlap only at the edges. An API picks the one whose meaning matches the
state it needs to show; the difference is in the meaning, and nothing in the code enforces it.

| Sentinel  | Question it answers                                  |
|-----------|------------------------------------------------------|
| `UNSET`   | Was anything supplied or set?                        |
| `MISSING` | Is the expected value present in the input?          |
| `DEFAULT` | Did the caller explicitly request default behaviour? |
| `EMPTY`   | Is there an associated value at all?                 |

## A note on identity

The three owned sentinels are falsy, and so are `None`, `False`, `0` and `""`; truth therefore never names one of them, and `==` is
no better than `is`. Write `value is UNSET`. `EMPTY` is not falsy: it keeps the behaviour of the `inspect` object it is, so a test
by truth would treat it differently from the other three, which is one more reason to compare by identity.

## A note on `EMPTY`

`EMPTY` is `inspect.Parameter.empty`, and that is also `inspect.Signature.empty`. A second object of the same meaning would split one
idea in two, so simplibs adopts the existing one and has no `EmptyType`. The type of the object (`type(EMPTY)`) is an
implementation detail of `inspect` and not a part of this vocabulary.

## A note on what survives

`copy.copy`, `copy.deepcopy` and `pickle` (every protocol) give back the very same owned sentinel, so a sentinel that is sent to
another process is still the sentinel there. How that works is described in [README_SENTINELS_TYPES](README_SENTINELS_TYPES.md#a-note-on-copy-and-pickle).

---

## 🧭 Table of Contents

* [`UNSET`](#unset)
* [`MISSING`](#missing)
* [`DEFAULT`](#default)
* [`EMPTY`](#empty)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-constants--the-four-sentinels)

---

### `UNSET`

The value of something that nobody supplied; it keeps "not given" apart from an explicit `None`.

**Type:**
* `UnsetType`, declared `Final`.

**Example usage:**
```python
from simplibs.sentinels import UNSET


def read(timeout: object = UNSET) -> str:
    if timeout is UNSET:
        return "omitted"
    if timeout is None:
        return "none"
    return "value"


read()        # -> 'omitted'
read(None)    # -> 'none'
read(5)       # -> 'value'
UNSET         # -> UNSET
```

**Three states.** `UNSET` means that the caller supplied nothing, `None` that the caller supplied `None`, any other object that the caller
supplied a value. The three stay apart only because `UNSET` is its own object.

**Under the hood:**
```python
from ..types import UnsetType

UNSET: Final = UnsetType()
```

> 💡 `UNSET` describes an argument. For an absent key in some input, the sentinel is `MISSING`.

[▲ Back to top](#-table-of-contents)

---

### `MISSING`

The value of something that was expected in some input and is not there.

**Type:**
* `MissingType`, declared `Final`.

**Example usage:**
```python
from simplibs.sentinels import MISSING


def look_up(data: dict, key: str) -> str:
    value = data.get(key, MISSING)
    if value is MISSING:
        return "absent"
    if value is None:
        return "none"
    return "value"


look_up({}, "a")              # -> 'absent'
look_up({"a": None}, "a")     # -> 'none'
look_up({"a": 1}, "a")        # -> 'value'
MISSING                       # -> MISSING
```

**Two kinds of nothing.** An absent key and a key that holds `None` are different facts about the input, and `dict.get` with a plain
`None` default would report them alike.

**Under the hood:**
```python
from ..types import MissingType

MISSING: Final = MissingType()
```

> 💡 `MISSING` describes the input. The sentinel for an argument that was not passed is `UNSET`.

[▲ Back to top](#-table-of-contents)

---

### `DEFAULT`

The value that means "use the normal behaviour", asked for on purpose.

**Type:**
* `DefaultType`, declared `Final`.

**Example usage:**
```python
from simplibs.sentinels import DEFAULT


def paint(color: object = DEFAULT) -> str:
    return "theme" if color is DEFAULT else str(color)


paint()           # -> 'theme'
paint(DEFAULT)    # -> 'theme'
paint("red")      # -> 'red'
DEFAULT           # -> DEFAULT
```

**A request, not an absence.** `UNSET` says that nothing was supplied; `DEFAULT` says that the default was asked for. The difference
matters when the default is worked out while the call runs and cannot be written in the signature.

**Under the hood:**
```python
from ..types import DefaultType

DEFAULT: Final = DefaultType()
```

[▲ Back to top](#-table-of-contents)

---

### `EMPTY`

The value that `inspect` reports for a parameter without a default or an annotation, adopted as it is.

**Type:**
* `inspect._empty`, declared `Final`: the very object `inspect.Parameter.empty`.

**Example usage:**
```python
import inspect
from simplibs.sentinels import EMPTY


def function(required, optional=1): ...


parameters = inspect.signature(function).parameters
parameters["required"].default is EMPTY    # -> True
parameters["optional"].default is EMPTY    # -> False
EMPTY is inspect.Parameter.empty           # -> True
EMPTY is inspect.Signature.empty           # -> True
```

**Adopted, not recreated.** `EMPTY` is not a `SentinelType` and has no type of its own here, so `simplibs.sentinels` does not create a
second "empty" next to the one that Python already has.

**Under the hood:**
```python
from inspect import Parameter as _Parameter

EMPTY: Final = _Parameter.empty
```

> 💡 `EMPTY` is truthy, unlike `UNSET`, `MISSING` and `DEFAULT`; always compare it with `is`.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

It raises nothing: a sentinel is a constant, and neither creating nor comparing one can fail.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#-constants--the-four-sentinels)
