from .base import run_pyright


def test_session_get_decoded_holds_any_session_value() -> None:
    """The session payload holds whatever the app stored, such as the user id as a str."""
    results = run_pyright(
        """\
from django.contrib.sessions.models import Session

def user_id(session: Session) -> str | None:
    return session.get_decoded().get("_auth_user_id")
"""
    )
    assert [r for r in results if r.type == "error"] == []
