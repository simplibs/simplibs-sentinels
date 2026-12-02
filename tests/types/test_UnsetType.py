from simplibs.sentinels import SentinelType, UnsetType


def test_the_type_gives_the_same_instance_every_time() -> None:
    assert UnsetType() is UnsetType()


def test_the_type_is_a_sentinel_type() -> None:
    assert issubclass(UnsetType, SentinelType)
    assert isinstance(UnsetType(), SentinelType)


def test_the_instance_is_written_as_UNSET() -> None:
    assert repr(UnsetType()) == "UNSET"


def test_the_instance_has_no_dict() -> None:
    assert not hasattr(UnsetType(), "__dict__")
