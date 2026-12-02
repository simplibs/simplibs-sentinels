import copy
import pickle

import pytest

from simplibs.sentinels import MISSING, MissingType

PROTOCOLS = range(pickle.HIGHEST_PROTOCOL + 1)


def test_MISSING_is_the_one_instance_of_MissingType() -> None:
    assert type(MISSING) is MissingType
    assert MISSING is MissingType()


def test_MISSING_is_written_as_MISSING() -> None:
    assert repr(MISSING) == "MISSING"
    assert str(MISSING) == "MISSING"


def test_MISSING_is_falsy() -> None:
    assert bool(MISSING) is False


def test_an_absent_key_and_a_key_holding_None_stay_two_different_states() -> None:
    def look_up(data: dict, key: str) -> str:
        value = data.get(key, MISSING)
        if value is MISSING:
            return "absent"
        if value is None:
            return "none"
        return "value"

    assert look_up({}, "a") == "absent"
    assert look_up({"a": None}, "a") == "none"
    assert look_up({"a": 1}, "a") == "value"


def test_copy_of_MISSING_is_MISSING() -> None:
    assert copy.copy(MISSING) is MISSING
    assert copy.deepcopy(MISSING) is MISSING


@pytest.mark.parametrize("protocol", PROTOCOLS)
def test_pickle_of_MISSING_is_MISSING(protocol: int) -> None:
    assert pickle.loads(pickle.dumps(MISSING, protocol)) is MISSING
