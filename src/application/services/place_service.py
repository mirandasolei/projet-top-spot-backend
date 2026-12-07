import os

from domain.category import Category
from domain.place import Place, PlaceStatus
from domain.user import User

from fastapi import UploadFile
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy.orm import selectinload

from application.errors.conflict_error import ConflictError
from application.errors.not_found_error import NotFoundError
from application.services.dtos.outputs.place_dto import (Place, PlaceAuthorDto, PlaceDto,to_place_author_dto)



import uuid
import bcrypt 
from enum import StrEnum
from pathlib import Path

DEFAULT_UPLOAD_DIR = "/app/uploads"
PHOTO_EXTENSIONS: dict[str, str] = {
    "image/jpeg": "jpg",
    "image/png": "png",
}


def to_place_author_dto(author: User) -> PlaceAuthorDto:
    return {
        "id": author.id,
        "nickname": author.nickname,
    }


class PlaceService:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def list(self) -> list[PlaceDto]:
        async with self._session_factory() as session:
            stmt = (
                select(Place)
                .options(selectinload(Place.category), selectinload(Place.author))
                .where(Place.status.in_([PlaceStatus.NEW, PlaceStatus.CONFIRMED]))
                .order_by(Place.created_at.desc())
            )
            places = await session.scalars(stmt)
            return [to_place_author_dto(place) for place in places]

    async def get_by_id(self, place_id: str) -> PlaceDto:
        async with self._session_factory() as session:
            stmt = (
                select(Place)
                .options(selectinload(Place.category), selectinload(Place.author))
                .where(Place.id == place_id)
            )
            place = await session.scalar(stmt)
            if place is None:
                raise NotFoundError("Place not found")
            return to_place_author_dto(place)

    async def _store_photo(self, photo: UploadFile) -> str:
        extension = PHOTO_EXTENSIONS.get(photo.content_type or "")
        if not extension:
            raise ValueError(f"Unsupported photo type: {photo.content_type}")

        file_name = f"{uuid.uuid4()}.{extension}"
        upload_dir = Path(os.getenv("UPLOAD_DIR") or DEFAULT_UPLOAD_DIR)
        upload_dir.mkdir(parents=True, exist_ok=True)

        content = await photo.read()
        (upload_dir / file_name).write_bytes(content)
        return file_name

    

    async def create(
        self,
        author_id: str, *,
        name: str,
        tips: str | None,
        photo: UploadFile,
        latitude: float,
        longitude: float,
        category_id: int,
        has_wifi: bool,
        has_power_outlets: bool, ) -> PlaceDto:

#La barra vertical | en Python significa "o" ; le avisa a Python y a mypy que aceptas ambos casos

        async with self._session_factory() as session:
            category = await session.get(Category, category_id)
            if category is None:
                raise NotFoundError("Category not found")

            author = await session.get(User, author_id)
            if author is None:
                raise NotFoundError("User not found")

            photo_path = await self._store_photo(photo)

            place = Place(
                name=name,
                tips=tips or "",
                photo_path=photo_path,
                latitude=latitude,
                longitude=longitude,
                has_wifi=has_wifi,
                has_power_outlets=has_power_outlets,
                status=PlaceStatus.NEW,
                author=author,
                category=category,
            )
            session.add(place)
            await session.commit()

            stmt = (
                select(Place)
                .options(selectinload(Place.category), selectinload(Place.author))
                .where(Place.id == place.id)
            )

            created_place = await session.scalar(stmt)
            if created_place is None:
                raise NotFoundError("Place not found")

            return to_place_author_dto(created_place)

        
#stmt  = variable donde guardas la consulta SQL armada en Python antes de enviarla a la base de datos
#selectinload, para cargar relaciones?
#* -> exige el nombre de cada parámetro y evita que alguien intercambie dos valores del mismo tipo