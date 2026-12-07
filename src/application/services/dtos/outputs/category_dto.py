from domain.category import Category
from typing import TypedDict

class CategoryDto(TypedDict):
    id: int
    name: str
    icon: str

def to_category_dto(category: Category) -> CategoryDto:
    return {
        "id": category.id,
        "name": category.name,
        "icon": category.icon
    }

