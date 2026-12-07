from dataclasses import dataclass

# Données nécessaires pour enregistrer une user. Le service ne connaît que ce
# type : il ignore tout de Pydantic et de la requête HTTP d'où viennent les
#Les classes de données d'entrée vont dans src/application/services/dtos/inputs


@dataclass(frozen=True)
class RegisterInput:
    
    email: str
    nickname: str
    password: str

@dataclass(frozen=True)
class LoginInput:
    
    email: str
    password: str


