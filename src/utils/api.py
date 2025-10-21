import pytest
from pydantic import BaseModel, ValidationError
from requests import Response


def check_and_get_json(response: Response, expected_status: int = 200):
    if response.status_code != expected_status:
        pytest.fail(
            f"Expected status {expected_status}, got {
                response.status_code}: {
                response.text}")
    try:
        response_json = response.json()
        return response_json
    except Exception as e:
        pytest.fail(f"Ошибка парсинга JSON: {e}\nResponse: {response.text}")


# надо изолировать отсюда в другой файл, придумать как
def validate_schema(data, model: BaseModel, isList: bool | None = None):
    try:
        if isList:
            return [model(**item) for item in data]
        return model(**data)
    except ValidationError as e:
        pytest.fail(f"Pydantic валидация структуры не прошла:\n{e}")


def try_get_field(data, field_name):
    try:
        return getattr(data, field_name)
    except ValidationError as e:
        pytest.fail(f"Pydantic в данной модели нет поля {field_name}:\n{e}")


"""
Универсальный валидатор ответа API:
- Проверка status_code
- Валидация схемы ответа через Pydantic
- Получение конкретного поля из результата (опционально)

:return: json ответа, поле из результата (опционально)
"""


def validate_response(
    response: Response,
    expected_status: int = 200,
    model: BaseModel | None = None,
    is_list: bool | None = None,
    return_field: str | None = None,
) -> BaseModel:
    response_json = check_and_get_json(response, expected_status)
    if not model:
        return response_json

    if is_list and len(response_json) == 0:
        pytest.fail(f"В ответе пустой массив")

    parsed_response = validate_schema(response_json, model, is_list)
    if return_field and not is_list:
        return response_json, try_get_field(parsed_response, return_field)
    return response_json

def validate_response_by_model(
    response: Response,
    model: BaseModel,
    expected_status: int = 200,
) -> BaseModel:
    response_json = check_and_get_json(response, expected_status)

    parsed_response = validate_schema(response_json, model)
    return response_json