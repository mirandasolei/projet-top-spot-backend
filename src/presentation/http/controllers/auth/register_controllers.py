from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from application.services.auth_service import AuthService
from application.errors.conflict_error import ConflictError

from presentation.http.validate import validate

from presentation.http.schemas.register_schema import RegisterUserSchema
from presentation.http.response import success_response
from application.services.dtos.inputs.auth_inputs import RegisterInput


class RegisterController:
    def __init__(self, application_auth_service: AuthService) -> None:
        self._auth_service = application_auth_service

    async def handle(self, request: Request) -> JSONResponse:

        try:
            body = await request.json()
        except Exception as error:
            body = None

        data = validate(RegisterUserSchema, body)    

#const input: RegisterInput = validate(registerSchema, body);

        try:
            user = await self._auth_service.register(
                RegisterInput(
                    email=data.email,
                    nickname=data.nickname,
                    password=data.password,
                )
            )

        except ConflictError as error:
            raise HTTPException(409, detail=str(error)) from error


        response = success_response(user, "User created")

        return JSONResponse(response, status_code=201)
               