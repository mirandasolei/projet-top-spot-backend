from fastapi import APIRouter

from application.services.auth_service import AuthService
from persistence.mariadb.data_source import session_factory

from presentation.http.controllers.auth.register_controllers import (
    RegisterController,
)

from presentation.http.controllers.auth.login_controllers import LoginController

#- **Routeurs** : un **APIRouter** par ressource dans **src/presentation/http/routes**, 
# qui construit son service et ses contrôleurs, puis est monté dans **src/app.py**.

auth_service = AuthService(session_factory) 

register = RegisterController(auth_service)

auth_routes = APIRouter()

auth_routes.post("/register")(register.handle)

login = LoginController(auth_service)

auth_routes.post("/login")(login.handle)
#prtimera parte de la llamada "cuando llegue post /",...
#entonces, segunda parte, llama a la funcion y entrega el metodo 


