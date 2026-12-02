from .base import run_pyright


def test_admin_template_attributes_default_to_none() -> None:
    """Django declares every admin template attribute as None until a subclass names a template."""
    results = run_pyright(
        """\
from django.contrib import admin
from django.contrib.auth.models import User

class UserAdmin(admin.ModelAdmin[User]):
    change_form_template = None
    change_list_template = "admin/users.html"
    delete_confirmation_template = None
    popup_response_template = None

def read(model_admin: admin.ModelAdmin[User]) -> None:
    reveal_type(model_admin.change_form_template)
"""
    )
    assert [r for r in results if r.type == "error"] == []
    assert [r.message for r in results] == ['Type of "model_admin.change_form_template" is "str | None"']
