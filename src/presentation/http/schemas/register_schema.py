from typing import Annotated

from pydantic import BaseModel, ConfigDict,StringConstraints,EmailStr


class RegisterUserSchema(BaseModel):
    model_config = ConfigDict(strict=True)

    email: Annotated[
        EmailStr, StringConstraints(strip_whitespace=True, min_length=2, max_length=80)
    ]
    nickname: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=3, max_length=30)
    ]
    password: Annotated[
        str, StringConstraints(strip_whitespace=False, min_length=8, max_length=60)
    ]
    #Le schéma ne contient pas de champ role
    # Au moins un ingrédient, chacun étant une chaîne non vide.


#chaque schema est independent, et peut seulement valider les donnes qu'il recoit. ex. id, get id; email, pasworrd,..post.