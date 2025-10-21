from pydantic import BaseModel, TypeAdapter


class ItemDTO(BaseModel):
    title: str
    description: str
    id: str
    owner_id: str

class ItemsListDTO(BaseModel):
    data: list[ItemDTO]
    count: int

ItemDTOAdapter = TypeAdapter(ItemDTO)
ItemsListDTOAdapter = TypeAdapter(ItemsListDTO)

class ItemBody(BaseModel):
    title: str
    description: str | None