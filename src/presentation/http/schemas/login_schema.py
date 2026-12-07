from typing import Annotated

from pydantic import BaseModel, ConfigDict,StringConstraints,EmailStr


class LoginSchema(BaseModel):
    model_config = ConfigDict(strict=True)

    email: Annotated[
        EmailStr, StringConstraints(strip_whitespace=True, min_length=2, max_length=80)
    ]
  
    password: Annotated[
        str, StringConstraints(strip_whitespace=False, min_length=8, max_length=60)
    ]