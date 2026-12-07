import time

from fastapi import Request
from fastapi.responses import JSONResponse

from presentation.http.response import success_response

_STARTED_AT = time.monotonic()


class GetHealthController:
    async def handle(self, request: Request) -> JSONResponse:
        response = success_response(
            {
                "status": "healthy",
                "uptime": f"{int(time.monotonic() - _STARTED_AT)}s",
            },
            "API is healthy!",
        )
        return JSONResponse(response)
