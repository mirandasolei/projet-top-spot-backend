from typing import Literal, TypedDict


class SuccessResponse[T](TypedDict):
    success: Literal[True]
    data: T
    message: str


class ErrorResponse(TypedDict):
    success: Literal[False]
    error: str


def success_response[T](data: T, message: str) -> SuccessResponse[T]:
    return {"success": True, "data": data, "message": message}


def error_response(error: str) -> ErrorResponse:
    return {"success": False, "error": error}
