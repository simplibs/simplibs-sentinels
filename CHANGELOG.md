# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.0.0] - 2026-12-02

### 🔄 Changed

* The package is laid out by kind: `types/` holds `SentinelType`, `UnsetType`, `MissingType` and `DefaultType`, `constants/` holds `UNSET`, `MISSING`, `DEFAULT` and `EMPTY`, one file for each; every name is still imported from `simplibs.sentinels`
* `SentinelType`, `UnsetType`, `MissingType` and `DefaultType` declare `__slots__ = ()`, so an instance has no `__dict__`
* The notes inside the files describe what the code does now; the comparison of the four sentinels moved to `docs/README_SENTINELS_CONSTANTS.md`
* Development Status is Production/Stable

### 🗑️ Removed

* The module `simplibs.sentinels.base`: `SentinelType` lives in `simplibs.sentinels.types` and is imported from `simplibs.sentinels`
* The modules `simplibs.sentinels.UNSET`, `simplibs.sentinels.MISSING`, `simplibs.sentinels.DEFAULT` and `simplibs.sentinels.EMPTY`: the constants are imported from `simplibs.sentinels`, their files are in `constants/`

### 🐛 Fixed

* A subclass of `SentinelType` made after `SentinelType()` had been called returned the instance of the base class; every subclass now has its own single instance
* `pickle` with protocols 0 and 1 produced a second object instead of the sentinel; `copy`, `deepcopy` and every `pickle` protocol now give back the same object

### ✨ Added

#### Exceptions

* The library defines no exceptions of its own and raises none
* Error names: none

#### Typing

* `py.typed` marker — the package ships its type information (declared in `package-data`, so it is part of the built wheel)

#### Documentation

* Main `README.md` with a quick start in four levels, the package structure, a quick reference of the sentinels and a table of how situations are reported
* Detailed references in `docs/`: `README_SENTINELS_CONSTANTS.md` (the four sentinels and which one to use) and `README_SENTINELS_TYPES.md` (the types, and how to write a sentinel of your own)

#### Tests & CI

* Test suite with 100 % coverage, mirroring the code in `tests/types/` and `tests/constants/`, with `tests/integration/` for what spans files, `test_public_api.py` and `test_architecture.py`
* GitHub Actions workflow (`.github/workflows/tests.yml`) running the test suite with coverage on Linux, Windows and macOS with Python 3.11, 3.12, 3.13 and 3.14, and a `tests` badge in the README
* `dev` extra: `pytest>=9.0` and `pytest-cov>=5.0`

#### Dependencies

* None: the library has no runtime dependency

---

## [0.2.0] - 2026-09-27

### Changed
- `EMPTY` now directly aliases `inspect.Parameter.empty`, preserving the canonical standard-library sentinel identity.
- `SentinelType` is now explicitly the implementation base for simplibs-owned sentinels rather than a required base for every public sentinel.
- Sentinel documentation and tests now distinguish simplibs-owned sentinels from externally adopted sentinel values.

### Added
- `EMPTY` is available as the shared simplibs import for Python's canonical empty sentinel.
- Dedicated type and identity tests for all public sentinel values.
- Documentation describing the semantic differences between `UNSET`, `MISSING`, `DEFAULT`, and `EMPTY`.

### Removed
- `EmptyType` — `EMPTY` no longer has a simplibs-owned implementation type.
- The previous custom `EmptyType` singleton implementation.

---

## [0.1.0] - 2026-03-29

### Added
- `SentinelType` — shared singleton base class for all sentinels.
- `UNSET` / `UnsetType` — signals that a parameter was not provided.
- `MISSING` / `MissingType` — signals that an expected value is absent from input data.
- `DEFAULT` / `DefaultType` — explicitly requests default behaviour.
- `EMPTY` / `EmptyType` — signals intentional emptiness, distinct from `None`.
- Full test coverage — singleton behaviour, repr, bool, isolation, and type checks.

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality
