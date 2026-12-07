from typing import Annotated

from pydantic import BaseModel, ConfigDict,StringConstraints,EmailStr

#zod

from fastapi import UploadFile
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

class CreatePlaceSchema(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    name: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=3, max_length=80)
    ]

    photo: UploadFile
    tips: Annotated[
        str | None, StringConstraints(strip_whitespace=True, max_length=500)] = None
    
    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)
    category_id: int = Field(gt=0)
    
    has_wifi: bool
    has_power_outlets: bool