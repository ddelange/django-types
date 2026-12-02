from .base import run_pyright


def test_salted_hmac_takes_a_keyword_only_algorithm() -> None:
    """Django 3.1 added `algorithm`, any hashlib name, after `secret` and keyword only."""
    results = run_pyright(
        """\
from django.utils.crypto import salted_hmac

digest = salted_hmac("salt", "value", algorithm="sha256").hexdigest()
reveal_type(digest)
salted_hmac("salt", "value", None, "sha256")
"""
    )
    assert [(r.type, r.line) for r in results] == [("information", 4), ("error", 5)]
