import inspect

from simplibs.sentinels import EMPTY, SentinelType


def test_EMPTY_is_inspect_Parameter_empty() -> None:
    assert EMPTY is inspect.Parameter.empty


def test_EMPTY_is_inspect_Signature_empty() -> None:
    assert EMPTY is inspect.Signature.empty


def test_EMPTY_stays_outside_the_sentinel_type_hierarchy() -> None:
    assert not isinstance(EMPTY, SentinelType)


def test_EMPTY_is_what_a_signature_reports_for_a_parameter_without_a_default() -> None:
    def function(required, optional=1) -> None: ...

    parameters = inspect.signature(function).parameters
    assert parameters["required"].default is EMPTY
    assert parameters["optional"].default is not EMPTY
