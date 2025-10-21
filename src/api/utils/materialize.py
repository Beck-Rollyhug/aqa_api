from requests import Response
from pydantic import TypeAdapter
from src.api.types import T
from src.api.utils.parse_json import parse_json
from src.api.utils.validate_schema import validate_schema


def materialize(resp: Response, adapter: TypeAdapter[T]) -> T:
    data = parse_json(resp)
    return validate_schema(data, adapter)
