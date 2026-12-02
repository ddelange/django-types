from .base import run_pyright


def test_request_carries_the_messages_storage() -> None:
    """MessageMiddleware stores the message storage on the request, and tests attach one by hand."""
    results = run_pyright(
        """\
from django.contrib.messages.storage.cookie import CookieStorage
from django.http import HttpRequest

def attach(request: HttpRequest) -> None:
    request._messages = CookieStorage(request)

def read(request: HttpRequest) -> None:
    reveal_type(request._messages)
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results] == ['Type of "request._messages" is "BaseStorage"']
