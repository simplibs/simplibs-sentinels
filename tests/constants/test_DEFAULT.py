import copy
import pickle

import pytest

from simplibs.sentinels import DEFAULT, DefaultType

PROTOCOLS = range(pickle.HIGHEST_PROTOCOL + 1)


def test_DEFAULT_is_the_one_instance_of_DefaultType() -> None:
    assert type(DEFAULT) is DefaultType
    assert DEFAULT is DefaultType()


def test_DEFAULT_is_written_as_DEFAULT() -> None:
    assert repr(DEFAULT) == "DEFAULT"
    assert str(DEFAULT) == "DEFAULT"


def test_DEFAULT_is_falsy() -> None:
    assert bool(DEFAULT) is False


def test_asking_for_the_default_is_told_apart_from_a_real_value() -> None:
    def paint(color: object = DEFAULT) -> str:
        if color is DEFAULT:
            return "theme"
        return str(color)

    assert paint() == "theme"
    assert paint(DEFAULT) == "theme"
    assert paint("red") == "red"


def test_copy_of_DEFAULT_is_DEFAULT() -> None:
    assert copy.copy(DEFAULT) is DEFAULT
    assert copy.deepcopy(DEFAULT) is DEFAULT


@pytest.mark.parametrize("protocol", PROTOCOLS)
def test_pickle_of_DEFAULT_is_DEFAULT(protocol: int) -> None:
    assert pickle.loads(pickle.dumps(DEFAULT, protocol)) is DEFAULT
