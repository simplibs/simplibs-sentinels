import copy
import pickle

import pytest

from simplibs.sentinels import UNSET, UnsetType

PROTOCOLS = range(pickle.HIGHEST_PROTOCOL + 1)


def test_UNSET_is_the_one_instance_of_UnsetType() -> None:
    assert type(UNSET) is UnsetType
    assert UNSET is UnsetType()


def test_UNSET_is_written_as_UNSET() -> None:
    assert repr(UNSET) == "UNSET"
    assert str(UNSET) == "UNSET"


def test_UNSET_is_falsy() -> None:
    assert bool(UNSET) is False


def test_omitting_an_argument_and_passing_None_stay_two_different_states() -> None:
    def read(timeout: object = UNSET) -> str:
        if timeout is UNSET:
            return "omitted"
        if timeout is None:
            return "none"
        return "value"

    assert read() == "omitted"
    assert read(None) == "none"
    assert read(5) == "value"


def test_copy_of_UNSET_is_UNSET() -> None:
    assert copy.copy(UNSET) is UNSET
    assert copy.deepcopy(UNSET) is UNSET


@pytest.mark.parametrize("protocol", PROTOCOLS)
def test_pickle_of_UNSET_is_UNSET(protocol: int) -> None:
    assert pickle.loads(pickle.dumps(UNSET, protocol)) is UNSET
