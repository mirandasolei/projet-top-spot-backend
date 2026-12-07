from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

from application.errors.not_found_error import NotFoundError
from application.services.category_service import CategoryService
from presentation.http.response import success_response
from presentation.http.schemas.category_id_param_schema import CategoryIdParamSchema
#llama a get_by_id(...) dentro de un try, y si salta NotFoundError la convierte en HTTPException(status_code=404, detail=str(error))

from presentation.http.validate import validate

class GetCategoryByIdController:
    def __init__(self, category_service: CategoryService) -> None:
        self._category_service = category_service

    async def handle(self, request: Request) -> JSONResponse:
        params = validate(CategoryIdParamSchema, request.path_params)
        try:
            category = await self._category_service.get_by_id(params.id)
        except NotFoundError as error:
            # Traduction de l'erreur métier (sans code HTTP) en réponse HTTP.
            raise HTTPException(404, detail=str(error)) from error

        response = success_response(category, "Category retrieved")

        return JSONResponse(response)

#catch = except 
#when commented, 500 response: "An unexpected error occurred"