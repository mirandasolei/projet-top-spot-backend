import time

from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse

from application.services.auth_service import AuthService
from persistence.mariadb.data_source import session_factory
from presentation.http.response import success_response
from application.errors.not_found_error import NotFoundError

class GetCurrentUserController:
    def __init__(self, auth_service: AuthService) -> None:
        self._auth_service = auth_service

    async def handle(self, request: Request) -> JSONResponse:
        user_id = request.state.user["sub"]

        try:
            user = await self._auth_service.get_current_user(user_id)
        except NotFoundError as error:
            raise HTTPException(404, detail=str(error)) from error

        
        response = success_response(
                    {user,"current user retrieved"}
                )
        return JSONResponse(response)
