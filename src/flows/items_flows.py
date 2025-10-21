from requests import Session

from src.api.api import ItemsAPI
from src.api.utils.ensure_ok_response import ensure_ok
from src.api.utils.materialize import materialize
from src.models.items import ItemBody, ItemDTOAdapter, ItemsListDTOAdapter, ItemDTO, ItemsListDTO


class ItemsFlows(ItemsAPI):
    def __init__(self, auth_session: Session, endpoint: str):
        super().__init__(auth_session, endpoint)

    def get_item(self, item_id: str):
        response = self.get(item_id)
        ensure_ok(response)
        return materialize(response, ItemDTOAdapter)

    def get_items(self, skip: int = 0, limit: int = 100):
        response = self.get(f"?skip={skip}&limit={limit}")
        ensure_ok(response)
        return materialize(response, ItemsListDTOAdapter)

    def create_item(self, data: ItemBody):
        body = data.model_dump(mode="json")
        response = self.post(json=body)
        ensure_ok(response)
        return materialize(response, ItemDTOAdapter)

    def create_items(self, items_data: list[ItemBody]):
        new_items: list[ItemDTO] = []
        for item in items_data:
            created = self.create_item(item)
            new_items.append(created)
        return new_items

    def update_item(self, item_id: str, data: ItemBody):
        body = data.model_dump(mode="json")
        response = self.put(item_id, json=body)
        ensure_ok(response)
        return materialize(response, ItemDTOAdapter)

    def delete_item(self, item_id: str):
        response = self.delete(item_id)
        ensure_ok(response)

    def delete_items(self, items: ItemsListDTO):
        items_list = items.model_dump()['data']
        for item in items_list:
            self.delete_item(item['id'])

    def create_and_get_item(self, data: ItemBody):
        create_item = self.create_item(data)
        get_item = self.get_item(create_item.id)
        return create_item, get_item

    def update_and_get_item(self, item_id: str, data: ItemBody):
        update_item = self.update_item(item_id, data)
        get_item = self.get_item(update_item.id)
        return update_item, get_item
