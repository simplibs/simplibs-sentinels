# ⚖️ `simplibs-sentinels`

[![PyPI](https://img.shields.io/pypi/v/simplibs-sentinels)](https://pypi.org/project/simplibs-sentinels/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-sentinels/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-sentinels/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-sentinels/actions)

**Four shared sentinel values that keep "not given", "not found", "use the default" and "nothing there" apart from `None`.**

`simplibs-sentinels` is the smallest library of the ecosystem and the one that every other can stand on. Its central idea
is that `None` is a value like any other, so it cannot also mean "nobody supplied one". The library gives each of those
states a separate identity: `UNSET`, `MISSING`, `DEFAULT` and `EMPTY`. It has no dependencies and only a handful of lines.

```python
from simplibs.sentinels import UNSET, UnsetType


def connect(timeout: int | None | UnsetType = UNSET) -> str:
    if timeout is UNSET:
        return "default timeout"
    if timeout is None:
        return "no timeout"
    return f"{timeout} seconds"


connect()        # -> 'default timeout'
connect(None)    # -> 'no timeout'
connect(5)       # -> '5 seconds'
```

---

## 🧭 The Core Philosophy

The usual way to say "no value" in Python is `None`. The trap is that `None` is also a value that people pass on purpose,
so a function cannot tell an omitted argument from an explicit `None`, and a lookup cannot tell an absent key from a key
that holds `None`. A plain `object()` per library fixes that locally, and leaves every library with its own copy of the
same idea. `simplibs-sentinels` takes those traps seriously:

* **One object per idea.** Each sentinel is a singleton, so `UnsetType() is UNSET` and identity is the whole check.
* **Compare with `is`.** The owned sentinels are falsy, but so are `None`, `0` and `""`, so truth never names one of them.
* **Survive the trip.** `copy`, `deepcopy` and every `pickle` protocol give back the very same object, also across processes.
* **Adopt, do not duplicate.** `EMPTY` is the existing `inspect.Parameter.empty`, not a second object for the same idea.
* **Layers that only look left.** `types` ← `constants` — the constants are built from the types, never the other way.

```python
from simplibs.sentinels import UNSET

timeout = None
timeout is UNSET    # -> False   None is a value, not "nothing given"
not timeout         # -> True    falsy is not the same as unset
```

---

## 📦 Installation

```bash
pip install simplibs-sentinels
```

Requires Python 3.11+. The library has no runtime dependencies (`dependencies = []`): it sits at the bottom of the ecosystem,
so that every other library can depend on it without a chain of its own.

---

## 🚀 Quick Start in 60 Seconds

### Level 1: Tell "not given" from `None`

```python
from simplibs.sentinels import UNSET


def label(text: object = UNSET) -> str:
    if text is UNSET:
        return "nothing given"
    if text is None:
        return "None given"
    return str(text)


label()        # -> 'nothing given'
label(None)    # -> 'None given'
label("a")     # -> 'a'
```

### Level 2: Tell an absent key from a key that holds `None`

```python
from simplibs.sentinels import MISSING

data = {"name": None}
data.get("name", MISSING)                # -> None
data.get("age", MISSING)                 # -> MISSING
data.get("age", MISSING) is MISSING      # -> True
```

### Level 3: Ask for the default, and read what `inspect` reports

```python
import inspect
from simplibs.sentinels import DEFAULT, EMPTY


def paint(color: object = DEFAULT) -> str:
    return "theme color" if color is DEFAULT else str(color)


def sample(required, optional=1): ...


paint()                                                  # -> 'theme color'
paint("red")                                             # -> 'red'
inspect.signature(sample).parameters["required"].default is EMPTY    # -> True
```

### Level 4: A sentinel of your own

```python
from simplibs.sentinels import SentinelType


class PendingType(SentinelType):
    __slots__ = ()

    def __repr__(self) -> str:
        return "PENDING"


PENDING = PendingType()
PENDING is PendingType()    # -> True
bool(PENDING)               # -> False
PENDING                     # -> PENDING
```

---

## 🛠️ Architecture & Package Structure

```
src/simplibs/sentinels/
├── types/       ◄── the base class and the three types that signatures name
└── constants/   ◄── the four sentinels themselves
```

The root of the package exports everything public, so nothing has to be imported from a folder: the four sentinels, the three
types that signatures name and the base `SentinelType`. The folders are the layers (`types` ← `constants`), and the files
inside them are not meant to be imported directly.

```python
from simplibs.sentinels import UNSET, MISSING, DEFAULT, EMPTY    # the sentinels
from simplibs.sentinels import UnsetType, MissingType            # types, for annotations
from simplibs.sentinels import SentinelType                      # the base, for a sentinel of your own
```

---

## 🔖 `constants/` — The four sentinels

Three of them are owned by simplibs; `EMPTY` is adopted from `inspect`. They answer four different questions, and an API picks the one whose meaning matches the state it needs to show.

| Sentinel  | Description                                                                          |
|-----------|--------------------------------------------------------------------------------------|
| `UNSET`   | A value was not supplied or has not been set (`UnsetType`).                          |
| `MISSING` | An expected value is absent from the input (`MissingType`).                          |
| `DEFAULT` | The default behaviour was explicitly requested (`DefaultType`).                      |
| `EMPTY`   | There is no associated value; the existing `inspect.Parameter.empty`, adopted as it is. |

➡️ [README_SENTINELS_CONSTANTS](https://github.com/simplibs/simplibs-sentinels/blob/main/docs/README_SENTINELS_CONSTANTS.md)

---

## 🧱 `types/` — The sentinel types

The base class that gives the owned sentinels their behaviour, and the three types that a signature can name, as in `int | None | UnsetType`.

| Type | Description |
|------|-------------|
| `SentinelType` | The base: one instance per class, falsy, the same object after `copy` and `pickle`. |
| `UnsetType`, `MissingType`, `DefaultType` | The types of `UNSET`, `MISSING` and `DEFAULT`; each adds only its name. |

➡️ [README_SENTINELS_TYPES](https://github.com/simplibs/simplibs-sentinels/blob/main/docs/README_SENTINELS_TYPES.md)

---

## 🎯 A Note on Scope

The package does **not** try to collect every sentinel-like object of the standard library. Most of them belong to one module or protocol (`argparse`, `subprocess`, `unittest.mock`) and gain nothing from being re-exported here, and a sentinel whose import path is already direct does not need a duplicate. The question that decides is: *is this a general concept that benefits from being part of the shared simplibs vocabulary?* Today the answer is the four values above.

---

## ⚠️ Exceptions

The library defines no exceptions of its own and raises none: a sentinel is a plain object, and nothing about it can be refused.

| Situation | How it is reported |
|-----------|--------------------|
| A sentinel type is called again | The same instance comes back; there is no error. |
| `SentinelType()` is called on the base itself | The single instance of the base comes back; there is no error. |
| A sentinel is compared with `==` | It behaves like any plain object, by identity; the check to write is `is`. |

Each helper README ends with the errors of its own package.

---

## 🔭 About the library, from the author's point of view

`simplibs-sentinels` was originally created for a very simple reason:
multiple simplibs libraries needed an `UNSET` sentinel, and defining that
sentinel independently in every library would create multiple sources of
truth.

The original goal was therefore to have one small, dependency-free library
that could provide a shared `UNSET` object to the rest of the ecosystem.

The intention was always to return to the library later and expand it with
other generally useful sentinel values.

When that time finally came, the question turned out to be less about
finding things to add and more about determining which things genuinely
belonged here.

The standard library contains many sentinel-like objects, but most of them
are specific to the API that owns them. Re-exporting those objects through
`simplibs.sentinels` would add another import path without providing a
meaningful abstraction.

Other concepts are useful in particular domains — for example configuration
states such as `AUTO` or `DISABLED` — but they are not sufficiently general
to justify making them part of this core library without a concrete need.

The one notable exception is `EMPTY`.

Python's `inspect` module already provides a canonical empty sentinel through
`inspect.Parameter.empty`, and that same object is also used by
`inspect.Signature.empty`. Creating another `EMPTY` object in `simplibs`
would unnecessarily split one established concept into two identities.

Starting with version `0.2.0`, `simplibs.sentinels.EMPTY` therefore adopts
the existing `inspect.Parameter.empty` object directly.

The result is intentionally small:

- `UNSET`, `MISSING`, and `DEFAULT` are concepts owned by `simplibs`;
- `EMPTY` is an existing canonical sentinel adopted by `simplibs`;
- domain-specific standard-library sentinels remain in their own APIs;
- no additional sentinel is added merely for completeness.

In that sense, the library's small size is not an unfinished feature list.
It is the result of deliberately keeping the lowest-level vocabulary small
and unambiguous.

---

---

## 🔗 Related libraries

* TODO(simplibs): the libraries that stand on `simplibs-sentinels`, one line each: **[`simplibs-<name>`](https://pypi.org/project/simplibs-<name>/)** — what it takes from here (`UNSET`, `MISSING` …).

---

## ☯️ About simplibs

All libraries in the **simplibs** (Simple Libraries) ecosystem share a common
engineering philosophy:

* **Dyslexia-friendly:**
We actively minimize cognitive load. Code is atomized into small, self-contained units,
files are named directly after the logical task they perform, and explanations describe
*why* something is designed, not just *what* it is.
* **Programmer's Zen:**
Nothing should be missing, and nothing should be superfluous. We value clean execution
paths and robust, understandable code architectures over rushed, messy feature sets.
* **Defensive Style:**
We actively anticipate edge cases and failure modes so that only safe operational paths
remain. Our code is built to degrade gracefully rather than crash unexpectedly.
* **Minimalism:**
Find the most direct path to the goal in as few operational steps as possible without
taking shortcuts on safety, readability, or completeness.
* **Code as Craft:**
Code should be pleasant to look at, readable at a glance, and evoke structural harmony.
We treat software engineering as a precision trade.

---

### 🤝 Contributing & Community

This is an **open-source project** built with love and care. We strongly believe in
community collaboration and welcome any feedback, bug reports, or feature ideas!

* **Want to contribute?** Feel free to open an Issue or submit a Pull Request.
* **Want to get in touch?** If you'd like to discuss the project further, collaborate,
  or just say hello, feel free to open a GitHub Issue or start a Discussion.

---

### 📝 License

This library is released under the **MIT License**. Build great things!

---
