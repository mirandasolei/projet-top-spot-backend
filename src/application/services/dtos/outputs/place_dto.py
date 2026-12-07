from typing import TypedDict
from datetime import datetime


from domain.place import Place, PlaceStatus
from application.services.dtos.outputs.category_dto import CategoryDto, to_category_dto

# Les clés restent en camelCase : ce sont celles du JSON exposé par l'API.
class PlaceAuthorDto(TypedDict):
    id: str
    nickname: str


def to_place_author_dto(place: Place) -> PlaceAuthorDto:
    return {
        "id": [place].id,
        "name": place.name,
        "tips": place.tips,
        "photo_path": place.photo_path,
        "longitude": place.longitude,
        "has_wifi": place.has_wifi,
        "has_power_outlets": place.has_wifi,
        "status" : place.status,
        "created_at" : place.created_at,
        "category" : to_category_dto(place.category),
        "author" : to_place_author_dto(place.author),
        

    }

class PlaceDto(TypedDict):
    id: str
    name: str
    tips: str
    photo_path: str
    latitude: float
    longitude: float
    has_wifi: bool 
    has_power_outlets: bool
    status: PlaceStatus
    created_at: datetime
    category: CategoryDto
    author: PlaceAuthorDto
