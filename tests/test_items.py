import pytest
from requests import Session

from src.config.constant import ITEM_URL
from src.flows.items_flows import ItemsFlows
from tests.utils.compare import is_models_data_not_equal, is_models_data_equal


def test_create_item(auth_session: Session, item_body):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_item_data, get_item_data = flows.create_and_get_item(item_body)
    is_models_data_equal(create_item_data, get_item_data)
    assert create_item_data.title == item_body.title
    assert create_item_data.description == item_body.description
    assert get_item_data.title == item_body.title
    assert get_item_data.description == item_body.description
    flows.delete_item(create_item_data.id)

@pytest.mark.negative
def test_create_item_with_no_title(
        auth_session: Session, item_body_empty_title):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data, get_data = flows.create_and_get_item(item_body_empty_title)
    flows.delete_item(create_data.id)

@pytest.mark.negative
def test_create_item_with_no_description(
        auth_session: Session, item_body_empty_description):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data, get_data = flows.create_and_get_item(
        item_body_empty_description)
    flows.delete_item(create_data.id)

@pytest.mark.negative
def test_create_item_with_long_title(
        auth_session: Session, item_body_too_long_title):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data, get_data = flows.create_and_get_item(item_body_too_long_title)
    flows.delete_item(create_data.id)

@pytest.mark.negative
def test_create_item_with_long_description(
        auth_session: Session, item_body_too_long_description):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data, get_data = flows.create_and_get_item(
        item_body_too_long_description)
    flows.delete_item(create_data.id)

@pytest.mark.negative
def test_delete_twice(auth_session: Session, item_body):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data, get_data = flows.create_and_get_item(item_body)
    flows.delete_item(create_data.id)
    flows.delete_item(create_data.id)


def test_update_get_item(auth_session: Session, item_body, item_update_body):
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data = flows.create_item(item_body)
    update_data, get_data = flows.update_and_get_item(
        create_data.id, item_update_body)
    is_models_data_equal(update_data, get_data)
    is_models_data_not_equal(update_data, create_data)
    assert create_data.title == item_body.title
    assert create_data.description == item_body.description
    assert update_data.title == item_update_body.title
    assert update_data.description == item_update_body.description
    assert get_data.title == item_update_body.title
    assert get_data.description == item_update_body.description
    flows.delete_item(create_data.id)


def test_get_items(auth_session: Session, item_body, generate_items):
    flows = ItemsFlows(auth_session, ITEM_URL)
    amount = 100
    items = generate_items(amount)
    flows.create_items(items)
    get_items = flows.get_items()
    flows.delete_items(get_items)

@pytest.mark.negative
def test_crud_item_with_no_token(
        auth_session: Session,
        item_body,
        item_update_body):
    auth_session.headers.pop("Authorization")
    flows = ItemsFlows(auth_session, ITEM_URL)
    create_data = flows.create_item(item_body)
    flows.update_and_get_item(
        create_data.id, item_update_body)
    flows.delete_item(create_data.id)
