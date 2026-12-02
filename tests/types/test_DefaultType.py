from simplibs.sentinels import SentinelType, DefaultType


def test_the_type_gives_the_same_instance_every_time() -> None:
    assert DefaultType() is DefaultType()


def test_the_type_is_a_sentinel_type() -> None:
    assert issubclass(DefaultType, SentinelType)
    assert isinstance(DefaultType(), SentinelType)


def test_the_instance_is_written_as_DEFAULT() -> None:
    assert repr(DefaultType()) == "DEFAULT"


def test_the_instance_has_no_dict() -> None:
    assert not hasattr(DefaultType(), "__dict__")
