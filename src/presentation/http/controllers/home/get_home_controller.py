from fastapi import Request
from fastapi.responses import JSONResponse

from presentation.http.response import success_response


class GetHomeController:
    async def handle(self, request: Request) -> JSONResponse:
        
        
        try:
            user = await request.json()
        except Exception as error:
            body = None



        response = success_response(
            {"name": "Top Spot API"}, "API information retrieved"
        )
        return JSONResponse(response)
