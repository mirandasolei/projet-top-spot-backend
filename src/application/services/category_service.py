from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from application.errors.conflict_error import ConflictError
from application.errors.not_found_error import NotFoundError
from application.services.dtos.outputs.category_dto import CategoryDto, to_category_dto
from domain.category import Category


class CategoryService:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def list_all(self) -> list[CategoryDto]:
        async with self._session_factory() as session:
            categories = await session.scalars(select(Category).order_by(Category.name.asc()))

            return [to_category_dto(category) for category in categories]

    async def get_by_id(self, id: int) -> CategoryDto:
        async with self._session_factory() as session:
            category = await session.get(Category, id)

        if category is None:
            raise NotFoundError("Category not found")
        
        
        return to_category_dto(category)



           

