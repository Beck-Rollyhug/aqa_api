from pydantic import TypeAdapter, ValidationError
from typing import Any
from src.api.types import T, ApiSchemaError


def validate_schema(data: Any, adapter: TypeAdapter[T]) -> T:
    try:
        return adapter.validate_python(data)
    except ValidationError as e:
        raise ApiSchemaError(str(e)) from e
