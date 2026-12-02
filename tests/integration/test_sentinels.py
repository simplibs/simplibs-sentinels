from itertools import combinations

import pytest

from simplibs.sentinels import (
    DEFAULT,
    EMPTY,
    MISSING,
    UNSET,
    DefaultType,
    MissingType,
    SentinelType,
    UnsetType,
)

SENTINELS = {"UNSET": UNSET, "MISSING": MISSING, "DEFAULT": DEFAULT, "EMPTY": EMPTY}
PAIRS = list(combinations(SENTINELS, 2))
OWNED = {"UNSET": UNSET, "MISSING": MISSING, "DEFAULT": DEFAULT}
TYPES = (UnsetType, MissingType, DefaultType)


@pytest.mark.parametrize(("first", "second"), PAIRS, ids=[f"{a}-{b}" for a, b in PAIRS])
def test_two_sentinels_are_never_the_same_object(first: str, second: str) -> None:
    assert SENTINELS[first] is not SENTINELS[second]


@pytest.mark.parametrize("name", sorted(SENTINELS))
def test_no_sentinel_is_none(name: str) -> None:
    assert SENTINELS[name] is not None


def test_the_three_types_are_three_unrelated_classes() -> None:
    for first, second in combinations(TYPES, 2):
        assert not issubclass(first, second)
        assert not issubclass(second, first)


@pytest.mark.parametrize("name", sorted(OWNED))
def test_an_owned_sentinel_is_falsy_and_a_sentinel_type(name: str) -> None:
    assert bool(OWNED[name]) is False
    assert isinstance(OWNED[name], SentinelType)


def test_EMPTY_is_not_falsy_like_the_owned_sentinels() -> None:
    assert bool(EMPTY) is True
