import pytest
from requests import Session
from faker import Faker

from src.api.utils.validate_response import validate_response
from src.config.constant import AUTH_URL, AUTH_HEADERS, API_HEADERS
from src.models.items import ItemBody
from src.utils.get_credentials import get_credentials

fake = Faker()


@pytest.fixture(scope="session")
def auth_session():
    auth_data = get_credentials()
    session = Session()
    response = session.post(AUTH_URL, data=auth_data, headers=AUTH_HEADERS)
    token = validate_response(response, with_field="access_token")
    session.headers.update(API_HEADERS)
    session.headers.update({"Authorization": f"Bearer {token}"})
    return session


@pytest.fixture()
def item_body() -> ItemBody:
    return ItemBody(
        title=fake.word().capitalize(),
        description=fake.sentence(nb_words=10)
    )


@pytest.fixture()
def invalid_item_body() -> ItemBody:
    return ItemBody(
        title="\n\t",
        description=""
    )


@pytest.fixture()
def item_body_empty_title() -> ItemBody:
    return ItemBody(
        title="",
        description=fake.sentence(nb_words=10)
    )

@pytest.fixture()
def item_body_empty_description() -> ItemBody:
    return ItemBody(
        title=fake.word().capitalize(),
        description=None
    )


@pytest.fixture()
def item_body_too_long_title() -> ItemBody:
    return ItemBody(
        title=fake.text(max_nb_chars=100000),
        description=fake.sentence(nb_words=10)
    )

@pytest.fixture()
def item_body_too_long_description() -> ItemBody:
    return ItemBody(
        title=fake.word().capitalize(),
        description=fake.text(max_nb_chars=100000)
    )


@pytest.fixture()
def item_update_body() -> ItemBody:
    return ItemBody(
        title=fake.word().capitalize(),
        description=fake.sentence(nb_words=10)
    )


@pytest.fixture()
def generate_items():
    def _generate(amount: int):
        items: list[ItemBody] = []
        for i in range(amount):
            title = f"[{i:04d}]" + fake.word().capitalize()
            description = fake.sentence(nb_words=10)
            item = ItemBody(title=title, description=description)
            items.append(item)
        return items

    return _generate

# пареметры фильтрации
# софпадение значений по параметрам фильтрации
