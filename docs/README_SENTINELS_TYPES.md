# 🧱 `sentinels/types` — The Sentinel Types

The types hold the behaviour of the sentinels that simplibs owns: `SentinelType` is the base, and `UnsetType`, `MissingType` and
`DefaultType` are the types that a signature can name. The sentinels themselves are made from them in `constants/`.

```python
from simplibs.sentinels import UNSET, UnsetType


def process(value: str | UnsetType = UNSET) -> None: ...


isinstance(UNSET, UnsetType)    # -> True
```

Every type is a singleton: calling it again returns the one instance, and that instance is falsy.

| You want to …                                              | Use                                           |
|------------------------------------------------------------|-----------------------------------------------|
| name an omitted argument in a signature                    | `UnsetType`                                   |
| name an absent value or a requested default in a signature | `MissingType`, `DefaultType`                  |
| make a sentinel of your own                                | `SentinelType` (see [below](#writing-a-sentinel-of-your-own)) |

## A note on one instance per class

Each class has its own instance, and a subclass starts with none: `__init_subclass__` clears the inherited attribute at the moment the
subclass is made. Without that, a subclass made after `SentinelType()` had been called would hand out the instance of the base.

## A note on `__slots__`

`__slots__ = ()` in the base and in every subclass keeps the instances free of a `__dict__`. A subclass that leaves it out still works
and only gets a `__dict__` again.

## A note on copy and pickle

`__reduce__` returns the class and no arguments, so copying or unpickling calls the class again and gets its single instance. The
default would not do for pickle protocols 0 and 1: they rebuild an object without calling `__new__`, which made a second object that
was no longer the sentinel.

---

## 🧭 Table of Contents

* [`SentinelType`](#sentineltype)
* [The three owned types](#the-three-owned-types)
* [Writing a sentinel of your own](#writing-a-sentinel-of-your-own)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-types--the-sentinel-types)

---

### `SentinelType`

The base of the owned sentinels: one instance per class, falsy, and the same object after `copy` and `pickle`.

**Returns:**
* `SentinelType`: the single instance of the class that is called, made on the first call.

**Example usage:**
```python
from simplibs.sentinels import SentinelType


class PendingType(SentinelType):
    __slots__ = ()


PendingType() is PendingType()     # -> True
SentinelType() is PendingType()    # -> False
bool(PendingType())                # -> False
```

**The instance is made in `__new__`.** There is no `__init__`, so nothing is set up twice and nothing can differ between two calls.

**Under the hood:**
```python
class SentinelType:
    __slots__ = ()

    _instance: ClassVar["SentinelType | None"] = None

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        cls._instance = None

    def __new__(cls) -> Self:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cast(Self, cls._instance)

    def __reduce__(self) -> tuple[type, tuple[()]]:
        return (type(self), ())

    def __bool__(self) -> bool:
        return False
```

> 💡 `EMPTY` is not a `SentinelType`; it is the object of `inspect`, adopted as it is.

[▲ Back to top](#-table-of-contents)

---

### The three owned types

`UnsetType`, `MissingType` and `DefaultType` add one thing to `SentinelType`: the name that `repr` shows.

| Type          | Its one instance | `repr`      | Stands for                           |
|---------------|------------------|-------------|--------------------------------------|
| `UnsetType`   | `UNSET`          | `UNSET`     | a value that was not provided        |
| `MissingType` | `MISSING`        | `MISSING`   | an expected value that is absent     |
| `DefaultType` | `DEFAULT`        | `DEFAULT`   | an explicit request for the default  |

**Example usage:**
```python
from simplibs.sentinels import UNSET, UnsetType, MissingType

UnsetType() is UNSET            # -> True
MissingType() is UNSET          # -> False
repr(UnsetType())               # -> 'UNSET'
```

**Under the hood** *(one of them)*:
```python
class UnsetType(SentinelType):
    __slots__ = ()

    def __repr__(self) -> str:
        return "UNSET"
```

> 💡 A signature names the type, a body compares with the constant: `x: int | UnsetType = UNSET`, then `x is UNSET`.

[▲ Back to top](#-table-of-contents)

---

### Writing a sentinel of your own

A sentinel of your own is a subclass of `SentinelType` with `__slots__ = ()` and a `__repr__`, and one instance made once.

**Example usage:**
```python
import pickle
from simplibs.sentinels import SentinelType


class PendingType(SentinelType):
    __slots__ = ()

    def __repr__(self) -> str:
        return "PENDING"


PENDING = PendingType()
PENDING is PendingType()                          # -> True
PENDING                                           # -> PENDING
pickle.loads(pickle.dumps(PENDING, 0)) is PENDING    # -> True
```

**What to leave alone.** `__new__`, `__bool__` and `__reduce__` already do the work; overriding them loses the single instance, the
falsy value or the identity after a pickle.

**Where to put it.** `pickle` finds a class by its module and name, so the class goes at the top of a module and not inside a
function. A class made inside a function can still be a sentinel, it only cannot be pickled.

> 💡 Compare it with `is` like the others: `value is PENDING`.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

It raises nothing: calling a sentinel type returns its instance, and no call is refused.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#-types--the-sentinel-types)
