from typing import Any

from fastapi import HTTPException
from pydantic import BaseModel, ValidationError


def validate[T: BaseModel](schema: type[T], data: Any) -> T:
    try:
        return schema.model_validate(data)
    except ValidationError as error:
        message = ", ".join(
            f"{'.'.join(str(part) for part in issue['loc'])}: {issue['msg']}"
            for issue in error.errors()
        )
        raise HTTPException(400, detail=f"Invalid request ({message})") from None
