from .base import run_pyright


def test_cursor_execute_takes_a_date_param_and_a_composable() -> None:
    """psycopg adapts a date, and executes a psycopg.sql Composed as it is."""
    results = run_pyright(
        """\
from datetime import date

from django.db import connection
from psycopg2 import sql

statement = sql.SQL("SELECT {}, %s").format(sql.Identifier("id"))
with connection.cursor() as cursor:
    cursor.execute("SELECT %s, %s", [date(2026, 1, 1), [1, 2]])
    cursor.execute("SELECT %(d)s", {"d": date(2026, 1, 1)})
    cursor.execute(statement, [date(2026, 1, 1)])
    cursor.executemany(statement, [[date(2026, 1, 1)], [None]])
"""
    )
    assert [r for r in results if r.type == "error"] == []


def test_cursor_execute_still_rejects_what_psycopg_cannot_adapt() -> None:
    """A model instance as a param and an int as the statement stay errors."""
    results = run_pyright(
        """\
from django.contrib.auth.models import User
from django.db import connection

with connection.cursor() as cursor:
    cursor.execute("SELECT %s", [User()])
    cursor.execute(1)
"""
    )
    assert [(r.type, r.line) for r in results] == [("error", 5), ("error", 6)]
