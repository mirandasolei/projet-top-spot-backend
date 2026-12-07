import os
from presentation.http.routes.category_routes import category_routes
from collections.abc import Callable
from contextlib import AbstractAsyncContextManager
from persistence.mariadb.data_source import session_factory

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException
from presentation.http.routes.auth_routes import auth_routes
from presentation.http.routes.place_routes import place_routes
from presentation.http.routes.me_routes import me_routes  

from presentation.http.middlewares.secure_headers_middleware import (
    SecureHeadersMiddleware,
)
from presentation.http.response import error_response
from presentation.http.routes.health_routes import health_routes
from presentation.http.routes.home_routes import home_routes

DEFAULT_UPLOAD_DIR = "/app/uploads"

type Lifespan = Callable[[FastAPI], AbstractAsyncContextManager[None]]


def create_app(lifespan: Lifespan | None = None) -> FastAPI:
    app = FastAPI(
        lifespan=lifespan,
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        redirect_slashes=False,
    )

    app.add_middleware(SecureHeadersMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["GET", "HEAD", "PUT", "POST", "DELETE", "PATCH"],
        allow_headers=["*"],
    )

    app.mount(
        "/uploads",
        StaticFiles(
            directory=os.environ.get("UPLOAD_DIR", DEFAULT_UPLOAD_DIR), check_dir=False
        ),
    )

    app.include_router(home_routes)
    app.include_router(health_routes, prefix="/health")
    app.include_router(category_routes, prefix="/categories")
    app.include_router(auth_routes, prefix="/auth")
    app.include_router(me_routes, prefix="/me")
    app.include_router(place_routes(session_factory),prefix="/places")
    

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(
        request: Request, error: StarletteHTTPException
    ) -> JSONResponse:
        if not isinstance(error, HTTPException) and error.status_code in (404, 405):
            return JSONResponse(error_response("Route not found"), status_code=404)
        return JSONResponse(
            error_response(str(error.detail)), status_code=error.status_code
        )

    @app.exception_handler(Exception)
    async def handle_unexpected_error(
        request: Request, error: Exception
    ) -> JSONResponse:
        return JSONResponse(
            error_response("An unexpected error occurred"), status_code=500
        )

    return app
