from fastapi import Request
from fastapi.responses import JSONResponse

from pydantic import BaseModel
from uuid import uuid 


from application.services.place_service import PlaceService
from presentation.http.response import success_response

class PlaceIdParamSchema(BaseModel):
    id: uuid







