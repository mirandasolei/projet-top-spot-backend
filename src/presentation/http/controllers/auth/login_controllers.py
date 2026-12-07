from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from application.services.auth_service import AuthService
from application.errors.unauthorized_error import UnauthorizedError

from presentation.http.validate import validate

from presentation.http.schemas.login_schema import LoginSchema
from presentation.http.response import success_response
from application.services.dtos.inputs.auth_inputs import LoginInput


class LoginController:
    def __init__(self, application_auth_service: AuthService) -> None:
        self._auth_service = application_auth_service

    async def handle(self, request: Request) -> JSONResponse:

        try:
            body = await request.json()
        except Exception as error:
            body = None

        data = validate(LoginSchema, body)    

        try:
            access_token = await self._auth_service.login(
                LoginInput(
                    email=data.email,
                    password=data.password,
                )
            )

        except UnauthorizedError as error:
            raise HTTPException(401, detail=str(error)) from error

        data = {"accessToken" : access_token}
        #diccionario

        response = success_response(access_token, "Logged in successfully")

        return JSONResponse(response, status_code=200)
               