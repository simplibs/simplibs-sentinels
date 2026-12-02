from typing import Any, ClassVar, Self, cast


class SentinelType:
    """Singleton, falsy base class of the sentinels owned by simplibs."""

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


_DESIGN_NOTES = """
# SentinelType

## Purpose
`SentinelType` is the base of the sentinels that simplibs owns. It gives them three properties: one instance per
class, a falsy value, and the same object after `copy` and `pickle`.

It is not a requirement for every public sentinel. `EMPTY` is the existing `inspect.Parameter.empty` and is adopted as
it is, so it stays outside this hierarchy.

## One Instance per Class
`_instance` is read and written through `cls`, and `__init_subclass__` gives every subclass its own empty `_instance`
the moment the subclass is made. *Why:* the attribute is inherited. Without the reset, a subclass made after
`SentinelType()` had been called would find the instance of the base and hand it out, so `Later()` would return a
`SentinelType`.

```text
UnsetType()   is UnsetType()     -> True
MissingType() is MissingType()   -> True
UnsetType()   is MissingType()   -> False
```

`SentinelType()` itself is allowed and has its own instance; it is not one of the public sentinels.

## Falsy, and Compared by Identity
Every owned sentinel is falsy. That is a convenience, not an identity: `None`, `False`, `0` and `""` are falsy too, so
a sentinel is always checked with `is`, never with `==` or by truth.

## Copy and Pickle
`__reduce__` returns `(type(self), ())`, so copying or unpickling calls the class again and gets its single instance.
*Why not the default:* pickle protocols 0 and 1 rebuild an object without calling `__new__`, which made a second
object that was no longer the sentinel.

## `__slots__`
`__slots__ = ()` here and in every subclass keeps the instances free of a `__dict__`. A subclass that leaves it out
still works, it only gets a `__dict__` again.

## Notes
- `__repr__` is not written here; every concrete sentinel defines its own public name.
- No `__init__` is needed; the instance is made in `__new__`.
"""
