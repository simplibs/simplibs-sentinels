from simplibs.sentinels import SentinelType, MissingType


def test_the_type_gives_the_same_instance_every_time() -> None:
    assert MissingType() is MissingType()


def test_the_type_is_a_sentinel_type() -> None:
    assert issubclass(MissingType, SentinelType)
    assert isinstance(MissingType(), SentinelType)


def test_the_instance_is_written_as_MISSING() -> None:
    assert repr(MissingType()) == "MISSING"


def test_the_instance_has_no_dict() -> None:
    assert not hasattr(MissingType(), "__dict__")
