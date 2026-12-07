from fastapi import APIRouter

from presentation.http.controllers.health.get_health_controller import (
    GetHealthController,
)

get_health = GetHealthController()

health_routes = APIRouter()

health_routes.get("")(get_health.handle)
