from typing import TypedDict

from domain.user import User, UserRole


# Les clés restent en camelCase : ce sont celles du JSON exposé par l'API.
class UserDto(TypedDict):
    id: str
    email: str
    nickname: str
    role: UserRole


# Convention : un service ne renvoie jamais une entité à la couche de
# présentation, toujours un DTO. Le DTO déclare ce que l'API expose : cost_price,
# donnée interne de l'entité Pizza, n'y figure pas et ne part donc jamais dans
# le JSON.

def to_user_dto(user: User) -> UserDto:
    return {
        "id": user.id,
        "email": user.email,
        "nickname": user.nickname,
        "role": user.role,
    }
   