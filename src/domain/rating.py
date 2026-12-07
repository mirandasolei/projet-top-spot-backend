from domain.entity import Entity
from datetime import datetime

from typing import TypedDict

from application.services.dtos.outputs.category_dto import CategoryDto
from application.services.dtos.outputs.place_dto import PlaceDto, PlaceAuthorDto


class Rating(Entity):
    __tablename__ = "rating"(Entity)


    @classmethod
    def register(cls, email: 
        str, nickname: str, plain_password: str, role: UserRole) -> Self:
            #create a new user that does not exist yet 

        from application.errors.conflict_error import ConflictError