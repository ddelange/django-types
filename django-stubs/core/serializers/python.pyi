from collections import OrderedDict
from collections.abc import Iterator
from typing import Any

from django.core.serializers import base
from django.core.serializers.base import DeserializedObject
from django.db.models.base import Model

class Serializer(base.Serializer):
    objects: list[Any] = ...
    def get_dump_object(self, obj: Model) -> OrderedDict[Any, Any]: ...

class Deserializer(base.Deserializer):
    handle_forward_references: bool
    using: str
    ignorenonexistent: bool
    field_names_cache: dict[type[Model], list[str]]
    def __init__(
        self,
        object_list: list[dict[str, Any]],
        *,
        using: str = ...,
        ignorenonexistent: bool = ...,
        **options: Any
    ) -> None: ...
    def __iter__(self) -> Iterator[DeserializedObject]: ...
    def __next__(self) -> DeserializedObject: ...
    @staticmethod
    def _get_model_from_node(model_identifier: str) -> type[Model]: ...
