from fastapi import Request
from fastapi.responses import JSONResponse

from application.services.category_service import CategoryService
from presentation.http.response import success_response


class ListCategoriesController:
    def __init__(self, category_service: CategoryService) -> None:
        self._category_service = category_service

    async def handle(self, request: Request) -> JSONResponse:
        categories = await self._category_service.list_all()
        response = success_response(categories, "Categories retrieved")

        return JSONResponse(response)