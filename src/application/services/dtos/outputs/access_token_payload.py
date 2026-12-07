
from domain.user import UserRole
#solo puede ser los 2 roles validos y dados, no puede ser cualquier str.

from typing import TypedDict
#//sirve para definir la forma exacta de un diccionario: qué claves lleva y que tipo.


class AccessTokenPayload (TypedDict) :
    sub : str
    role : UserRole

#sub (subject) est le nom standard du champ qui identifie l'utilisateur dans un JWT


   
