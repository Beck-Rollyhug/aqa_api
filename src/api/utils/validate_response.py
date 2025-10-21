import requests


def validate_response(response: requests.Response, with_field: str):
    assert response.status_code == 200, f"Failed: {
        response.status_code}, {
        response.text}"
    token = response.json().get(with_field)
    assert token, f"No {with_field} found"
    return token