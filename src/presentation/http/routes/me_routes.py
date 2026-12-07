from fastapi import APIRouter, Depends

from application.services.auth_service import AuthService
from persistence.mariadb.data_source import session_factory
from presentation.http.controllers.me.get_current_user_controller import (GetCurrentUserController,)


from presentation.http.middlewares.authenticate_middleware import (
    authenticate_middleware,
)

auth_service = AuthService(session_factory)

get_current_user = GetCurrentUserController(auth_service)

me_routes = APIRouter(dependencies=[Depends(authenticate_middleware)])
#guardia de seguridad de todo el router /me

me_routes.get("")(get_current_user.handle)