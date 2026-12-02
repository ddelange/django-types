from collections.abc import Callable
from datetime import date
from typing import Any

from django.contrib import admin
from django.contrib.admin.filters import EmptyFieldListFilter
from django.contrib.admin.views.main import ChangeList
from django.db.models import QuerySet
from django.http import HttpRequest
from django.http.response import HttpResponseBase
from typing_extensions import assert_type

from .models import Comment, IndexModel, Post


@admin.register(IndexModel)
class IndexModelAdmin(admin.ModelAdmin[IndexModel]):
    list_display = [
        "pub_date",
        "title",
        "author",
        "height",
        "weight",
    ]
    list_filter = [
        ("author", EmptyFieldListFilter),
        "pub_date",
    ]


class ActionsAdmin(admin.ModelAdmin[IndexModel]):
    @admin.action(description="Archive")
    def archive(self, request: HttpRequest, queryset: QuerySet[IndexModel]) -> None: ...

    def get_actions(self, request: HttpRequest) -> dict[str, tuple[Callable[..., HttpResponseBase | None], str, str]]:
        # An action returning None (Django's usual) goes into the actions map.
        actions = super().get_actions(request)
        actions.pop("delete_selected", None)
        actions["archive"] = (ActionsAdmin.archive, "archive", "Archive")
        return actions


class AuthorFilter(admin.SimpleListFilter):
    title = "author"
    parameter_name = "author"

    def lookups(self, request: HttpRequest, model_admin: admin.ModelAdmin[IndexModel]) -> list[tuple[str, str]]:
        return [("anonymous", "Anonymous")]


def filter_from_query_string(request: HttpRequest, model_admin: admin.ModelAdmin[IndexModel]) -> AuthorFilter:
    # The changelist hands every list filter the query string as lists, as QueryDict.lists() reads it.
    return AuthorFilter(request, dict(request.GET.lists()), IndexModel, model_admin)


def filter_params(changelist: ChangeList) -> None:
    assert_type(changelist.get_filters_params(), dict[str, list[str]])


class InitialDataAdmin(admin.ModelAdmin[IndexModel]):
    def get_changeform_initial_data(self, request: HttpRequest) -> dict[str, Any]:
        # The add form takes any Python value as a field's initial value, not only query string text.
        initial = super().get_changeform_initial_data(request)
        initial["pub_date"] = date(2026, 1, 1)
        return initial


class CommentInline(admin.TabularInline[Comment, Post]):
    model = Comment

    def has_change_permission(self, request: HttpRequest, obj: Post | None = None) -> bool:
        # Django passes the parent object being edited, not an inline row.
        return obj is not None


class PublishedFilter(admin.SimpleListFilter):
    title = "published"
    parameter_name = "published"

    def lookups(self, request: HttpRequest, model_admin: admin.ModelAdmin[IndexModel]) -> list[tuple[str, str]]:
        return [("yes", "Yes")]

    # The changelist lists the choices, so a list is as valid a return as a generator.
    def choices(self, changelist: ChangeList) -> list[dict[str, str | bool]]:
        return [{"selected": self.value() is None, "display": "All", "query_string": ""}]

    def queryset(self, request: HttpRequest, queryset: QuerySet[IndexModel]) -> QuerySet[IndexModel]:
        return queryset
