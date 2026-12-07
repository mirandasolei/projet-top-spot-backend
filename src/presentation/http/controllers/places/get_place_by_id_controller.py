from fastapi import HTTPException, Request

from fastapi.responses import JSONResponse

from pydantic import ValidationError
from application.errors.not_found_error import NotFoundError
from application.services.place_service import PlaceService

from presentation.http.response import success_response
from presentation.http.schemas.place_id_param_schema import PlaceIdParamSchema


class GetPlaceByIdController:
    def __init__(self, place_service: PlaceService) -> None:
        self._place_service = place_service

    async def handle(self, request: Request) -> JSONResponse:
        raw_id = request.path_params.get("id")
        
        try:
            params = PlaceIdParamSchema(id=raw_id)
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail="Invalid place id") from exc

        try:
            place = await self._place_service.get_by_id(str(params.id))

        except NotFoundError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc

        return success_response(place, "place retrieved")