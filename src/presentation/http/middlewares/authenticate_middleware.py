from fastapi import HTTPException, Request

from application.errors.unauthorized_error import UnauthorizedError
from application.services.auth_service import AuthService
from persistence.mariadb.data_source import session_factory

auth_service = AuthService(session_factory)

async def authenticate_middleware(request: Request) -> None:
    
    authorization = request.headers.get("Authorization")
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401, detail="Missing bearer token")

    token = authorization.removeprefix("Bearer ")
    
    try:
        request.state.user = auth_service.verify_access_token(token)

    except UnauthorizedError as error:
        raise HTTPException(401, detail=str(error))