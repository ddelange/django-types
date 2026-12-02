from .base import run_pyright


def test_url_resolver_holds_url_patterns_and_resolvers() -> None:
    """Django walks a resolver's url_patterns, which hold URLPattern and nested URLResolver objects."""
    results = run_pyright(
        """\
from django.urls import URLPattern, URLResolver

def children(resolver: URLResolver) -> list[URLPattern | URLResolver]:
    return resolver.url_patterns

def describe(route: URLPattern | URLResolver) -> str:
    return route.pattern.describe()
"""
    )
    assert [r for r in results if r.type == "error"] == []
