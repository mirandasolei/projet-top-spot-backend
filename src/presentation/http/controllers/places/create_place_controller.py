from fastapi import HTTPException, Request, UploadFile
from fastapi.responses import JSONResponse

from application.errors.not_found_error import NotFoundError
from application.services.place_service import PlaceService, PlaceStatus
from presentation.http.response import success_response

class CreatePlaceController:
    def __init__(self, place_service: PlaceService) -> None:
        self._place_service = place_service

        return success_response("Places retrieved")