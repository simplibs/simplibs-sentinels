import copy
import pickle

import pytest

from simplibs.sentinels import SentinelType

PROTOCOLS = range(pickle.HIGHEST_PROTOCOL + 1)


class _Pickled(SentinelType):
    __slots__ = ()


def test_the_base_class_gives_the_same_instance_every_time() -> None:
    assert SentinelType() is SentinelType()


def test_a_subclass_has_its_own_single_instance() -> None:
    class Sub(SentinelType):
        __slots__ = ()

    assert type(Sub()) is Sub
    assert Sub() is Sub()
    assert Sub() is not SentinelType()


def test_two_subclasses_do_not_share_an_instance() -> None:
    class First(SentinelType):
        __slots__ = ()

    class Second(SentinelType):
        __slots__ = ()

    assert First() is not Second()
    assert type(Second()) is Second


def test_a_subclass_made_after_the_base_was_called_has_its_own_instance() -> None:
    SentinelType()

    class Later(SentinelType):
        __slots__ = ()

    assert type(Later()) is Later
    assert Later() is Later()


def test_a_subclass_of_a_subclass_has_its_own_instance() -> None:
    class Parent(SentinelType):
        __slots__ = ()

    Parent()

    class Child(Parent):
        __slots__ = ()

    assert type(Child()) is Child
    assert Child() is not Parent()
    assert isinstance(Child(), Parent)


def test_every_instance_is_falsy() -> None:
    class Sub(SentinelType):
        __slots__ = ()

    assert bool(SentinelType()) is False
    assert bool(Sub()) is False


def test_an_instance_has_no_dict() -> None:
    class Sub(SentinelType):
        __slots__ = ()

    assert not hasattr(SentinelType(), "__dict__")
    assert not hasattr(Sub(), "__dict__")


def test_a_subclass_without_slots_still_works_but_gets_a_dict() -> None:
    class Loose(SentinelType):
        pass

    assert Loose() is Loose()
    assert hasattr(Loose(), "__dict__")


def test_copy_gives_back_the_same_object() -> None:
    assert copy.copy(_Pickled()) is _Pickled()


def test_deepcopy_gives_back_the_same_object() -> None:
    assert copy.deepcopy(_Pickled()) is _Pickled()


@pytest.mark.parametrize("protocol", PROTOCOLS)
def test_pickle_gives_back_the_same_object(protocol: int) -> None:
    assert pickle.loads(pickle.dumps(_Pickled(), protocol)) is _Pickled()
