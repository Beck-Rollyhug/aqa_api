from requests import Session, Response

from src.api.utils.ensure_ok_response import ensure_no_error


class ItemsAPI:
    def __init__(self, auth_session: Session, endpoint: str):
        self.auth_session = auth_session
        self.endpoint = endpoint

    def _request(self, method: str, path: str = '', **kwargs):
        response = self.auth_session.request(
            method, f"{self.endpoint}/{path}", **kwargs)
        ensure_no_error(response)
        return response

    def get(self, path: str = '', **kwargs) -> Response:
        return self._request("get", path, **kwargs)

    def post(self, path: str = '', **kwargs) -> Response:
        return self._request("post", path, **kwargs)

    def put(self, path: str = '', **kwargs) -> Response:
        return self._request("put", path, **kwargs)

    def delete(self, path: str = '', **kwargs) -> Response:
        return self._request("delete", path, **kwargs)
