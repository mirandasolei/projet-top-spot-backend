from fastapi import APIRouter

from presentation.http.controllers.home.get_home_controller import GetHomeController

get_home = GetHomeController()

home_routes = APIRouter()

home_routes.get("/")(get_home.handle)
