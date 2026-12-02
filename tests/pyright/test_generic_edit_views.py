from .base import run_pyright


def test_form_and_delete_views_take_any_url_arguments() -> None:
    """A view forwards the *args a URL resolver gave it, and overrides get with the named URL argument."""
    results = run_pyright(
        """\
from django import forms
from django.http import HttpRequest, HttpResponse
from django.views.generic import DeleteView, FormView
from django.views.generic.edit import ProcessFormView


class Form(forms.Form): ...

class Forwarding(ProcessFormView):
    def get(self, request: HttpRequest, *args: object, **kwargs: object) -> HttpResponse:
        return super().get(request, *args, **kwargs)

    def post(self, request: HttpRequest, *args: object, **kwargs: object) -> HttpResponse:
        return super().post(request, *args, **kwargs)

    def put(self, *args: object, **kwargs: object) -> HttpResponse:
        return super().put(*args, **kwargs)


class Named(FormView[Form]):
    def get(self, request: HttpRequest, price: int) -> HttpResponse:
        return super().get(request, price=price)


class Removing(DeleteView):
    def post(self, request: HttpRequest, *args: object, **kwargs: object) -> HttpResponse:
        return super().post(request, *args, **kwargs)

    def delete(self, request: HttpRequest, *args: object, **kwargs: object) -> HttpResponse:
        return super().delete(request, *args, **kwargs)
"""
    )
    assert [r for r in results if r.type == "error"] == []
