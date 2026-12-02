from .base import run_pyright


def test_execute_wrapper_is_a_context_manager() -> None:
    """Django decorates execute_wrapper with contextmanager, so a with statement takes it."""
    results = run_pyright(
        """\
from collections.abc import Callable
from typing import Any

from django.db import connections

def wrapper(execute: Callable[..., Any], sql: str, params: Any, many: bool, context: Any) -> Any:
    return execute(sql, params, many, context)

with connections["default"].execute_wrapper(wrapper):
    pass
"""
    )
    assert [r for r in results if r.type == "error"] == []
