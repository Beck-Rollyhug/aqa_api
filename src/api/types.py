from typing import TypeVar

T = TypeVar("T")

class ApiError(Exception):
    pass

class ApiSchemaError(ApiError):
    pass

class ApiTransportError(ApiError):
    pass