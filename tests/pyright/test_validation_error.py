from .base import run_pyright


def test_validation_error_takes_dicts_and_lists_of_messages() -> None:
    """ValidationError takes a dict of message lists and a list of messages, which invariance rejects when the nesting is spelled out."""
    results = run_pyright(
        """\
from django.core.exceptions import ValidationError

def many(errors: dict[str, list[str]], flat: list[str], one: dict[str, str]) -> None:
    ValidationError(errors)
    ValidationError(flat)
    ValidationError(one)
    ValidationError("message", code="invalid")
"""
    )
    assert [r for r in results if r.type == "error"] == []
