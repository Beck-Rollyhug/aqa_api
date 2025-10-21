import pytest
from pydantic import BaseModel


def is_models_data_equal(expected: BaseModel, actual: BaseModel):
    expected_dump = expected.model_dump(exclude_unset=True)
    actual_dump = actual.model_dump(exclude_unset=True)
    if expected_dump != actual_dump:
        pytest.fail(f"Данные ответа не совпадают с ожидаемыми:\n"
                    f"Expected: {expected_dump}\n"
                    f"Actual:   {actual_dump}")


def is_models_data_not_equal(expected: BaseModel, actual: BaseModel):
    expected_dump = expected.model_dump(exclude_unset=True)
    actual_dump = actual.model_dump(exclude_unset=True)
    if expected_dump == actual_dump:
        pytest.fail(f"Данные ответа совпадают с ожидаемыми:\n"
                    f"Expected: {expected_dump}\n"
                    f"Actual:   {actual_dump}")
