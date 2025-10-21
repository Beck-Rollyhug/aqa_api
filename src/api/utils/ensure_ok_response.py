from requests import Response
from src.api.types import ApiTransportError

def ensure_no_error(resp: Response) -> None:
    ok = (resp.status_code < 400)
    if not ok:
        snippet = (resp.text or "")[:1000]
        raise ApiTransportError(
            f"HTTP {
                resp.status_code} for {
                resp.request.method} {
                resp.request.url}\n{snippet}")

def ensure_ok(resp: Response, expect: int = 200) -> None:
    ok = (resp.status_code == expect)
    if not ok:
        snippet = (resp.text or "")[:1000]
        raise ApiTransportError(
            f"HTTP {
                resp.status_code} for {
                resp.request.method} {
                resp.request.url}\n{snippet}")
