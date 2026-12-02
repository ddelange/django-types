from .base import run_pyright


def test_many_to_many_manager_takes_primary_keys() -> None:
    """add, remove and set take instances or primary keys on a many to many manager."""
    results = run_pyright(
        """\
from django.db.models import Model
from django.db.models.manager import ManyToManyRelatedManager

def link(manager: ManyToManyRelatedManager[Model, Model], keys: set[int]) -> None:
    manager.set(keys)
    manager.add(1, 2)
    manager.remove(3)
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_many_to_many_manager_async_takes_primary_keys() -> None:
    results = run_pyright(
        """\
from django.db.models import Model
from django.db.models.manager import ManyToManyRelatedManager

async def link(manager: ManyToManyRelatedManager[Model, Model], keys: set[int]) -> None:
    await manager.aset(keys)
    await manager.aadd(1)
    await manager.aremove(2)
"""
    )
    assert [r for r in results if r.type == "error"] == []
