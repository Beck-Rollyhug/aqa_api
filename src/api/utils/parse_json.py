from requests import Response
from json import JSONDecodeError
from typing import Any
from src.api.types import ApiTransportError


def parse_json(resp: Response) -> Any:
    try:
        return resp.json()
    except JSONDecodeError as e:
        raise ApiTransportError(
            f"Invalid JSON from {
                resp.request.method} {
                resp.request.url}") from e
