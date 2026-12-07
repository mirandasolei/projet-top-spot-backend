
from fastapi import Request
from fastapi.responses import JSONResponse

from application.services.place_service import PlaceService
from presentation.http.response import success_response


class ListPlacesController:
    def __init__(self, place_service: PlaceService) -> None:
        self._place_service = place_service

    async def handle(self, request: Request) -> JSONResponse:
        
        places = await self._place_service.list()
        
        return success_response(places, "Places retrieved")