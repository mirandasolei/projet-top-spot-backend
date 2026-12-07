from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from application.services.auth_service import AuthService
from persistence.mariadb.data_source import session_factory

#from presentation.http.controllers.auth.register_controllers import (RegisterController,)
#from presentation.http.controllers.auth.login_controllers import LoginController

from application.services.place_service import PlaceService
from persistence.mariadb.data_source import session_factory


from presentation.http.controllers.places.create_place_controller import (
    CreatePlaceController,
)
from presentation.http.controllers.places.get_place_by_id_controller import (
    GetPlaceByIdController,
)
from presentation.http.controllers.places.list_places_controller import (
    ListPlacesController,
)


from presentation.http.middlewares.authenticate_middleware import (
    authenticate_middleware,
)


place_service = PlaceService(session_factory)
list_places = ListPlacesController(place_service)
get_place_by_id = GetPlaceByIdController(place_service)
create_place = CreatePlaceController(place_service)

place_routes = APIRouter(dependencies=[Depends(authenticate_middleware)])


@place_routes.get("")
async def list_all_places(request: Request) -> JSONResponse:
    return await list_places.handle(request)


@place_routes.get("/{id}")
async def get_one_place(request: Request) -> JSONResponse:
    return await get_place_by_id.handle(request)


@place_routes.post("")
async def create_one_place(request: Request) -> JSONResponse:
    return await create_place.handle(request)

#registra una ruta HTTP. "" slo responde a peticiones http