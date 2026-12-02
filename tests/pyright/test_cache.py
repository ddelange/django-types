from .base import run_pyright


def test_base_cache_contracts() -> None:
    """Cached values are whatever was stored, and delete reports whether the key existed."""
    results = run_pyright(
        """\
from collections.abc import Iterable

from django.core.cache.backends.base import BaseCache

def read(cache: BaseCache) -> None:
    reveal_type(cache.get_many(["a"]))
    reveal_type(cache.delete("a"))
    reveal_type(cache.set_many({"a": 1}))

class Wrapped(BaseCache):
    def get_many(self, keys: Iterable[str], version: int | None = None) -> dict[str, object]: ...
    def delete(self, key: str, version: int | None = None) -> bool: ...
    def set_many(self, data: dict[str, object], timeout: int | None = None, version: int | None = None) -> list[str]: ...
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results] == [
        'Type of "cache.get_many(["a"])" is "dict[str, Any]"',
        'Type of "cache.delete("a")" is "bool"',
        'Type of "cache.set_many({ "a": 1 })" is "list[str]"',
    ]


def test_base_cache_async_delete_returns_bool() -> None:
    results = run_pyright(
        """\
from django.core.cache.backends.base import BaseCache

async def read(cache: BaseCache) -> None:
    reveal_type(await cache.adelete("a"))
"""
    )
    assert [r.message for r in results] == ['Type of "await cache.adelete("a")" is "bool"']
