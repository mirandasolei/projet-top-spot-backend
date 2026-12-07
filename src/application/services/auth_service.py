from sqlalchemy import select, or_
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from application.errors.conflict_error import ConflictError
from application.errors.not_found_error import NotFoundError
from application.services.dtos.inputs.auth_inputs import RegisterInput
from application.services.dtos.outputs.access_token_payload import AccessTokenPayload
from application.services.dtos.outputs.user_dto import UserDto, to_user_dto
#from domain.category import Category
from domain.user import UserRole, User

from application.services.jwt_secret import get_jwt_secret
import time
import jwt

from application.errors.unauthorized_error import UnauthorizedError
from application.services.dtos.inputs.auth_inputs import LoginInput


ACCESS_TOKEN_DURATION_IN_SECONDS = 15 * 60
JWT_ALGORITHM = "HS256"
#una función simple no necesita clase ;firmar/verificar el token es responsabilidad de AuthService

class AuthService:
    def __init__(self, session_factory: async_sessionmaker[AsyncSession]) -> None:
        self._session_factory = session_factory

    async def register(self, input: RegisterInput) -> UserDto:
        async with self._session_factory() as session:
            existing_user = await session.scalar(
                select(User).where(or_(User.email == input.email, User.nickname == input.nickname))
        
            )

            if existing_user is not None:
                raise ConflictError("A user with this email or nickname already exists")



            # Les règles propres à la user (email, nickname, password) sont vérifiées
            # par l'entité elle-même ; le service garde celles qui demandent la
            # base de données, comme l'unicité du nom.
            user = User.register(
                input.email,
                input.nickname,
                input.password,
                UserRole.contributor
            )
            

            session.add(user)
            await session.commit()

            return to_user_dto(user)

    
    async def login(self, input: LoginInput) -> str:
        async with self._session_factory() as session:
            user = await session.scalar(
                    select(User).where(User.email == input.email)
            
                )

            if user is None or not user.verify(input.password):
                    raise  UnauthorizedError("Invalid email or password")
                
        return self._sign_access_token(user)




    def _sign_access_token(self, user: User)-> str:

        now : int
        now = time.time()
        
        payload : AccessTokenPayload

        payload = {
            "sub" :  user.id,
            "role" : user.role
        }

        return jwt.encode(
            {
            **payload, 
            "iat" : now,
            "exp" : now + ACCESS_TOKEN_DURATION_IN_SECONDS,
            },

             get_jwt_secret(),
             JWT_ALGORITHM,
        )
    

    def verify_access_token(self, access_token: str) -> AccessTokenPayload:
        
        try:
            payload = jwt.decode(
                access_token,
                get_jwt_secret(),
                algorithms=[JWT_ALGORITHM],
            )

#constantes(valores fijos de configuración que nunca cambian mientras corre la API)
           
            return {
                "sub": str(payload["sub"]),
                "role": UserRole(payload["role"]),
            }
        
        except Exception as error:
            print("TOKEN:", repr(access_token), "ERROR:", repr(error), flush=True)
            raise UnauthorizedError("Invalid or expired token")
        


    async def get_current_user(self, user_id: str) -> UserDto:
        async with self._session_factory() as session:
            user = await session.get(User, user_id)

            if user is None:
                raise NotFoundError("User not found")

            return to_user_dto(user)




#time. = Math.floor(Date.now() / 1000)
#AccessTokenPayload is a dictionary.
#** = ... --> copiar un diccionario dentro de otro en Python
# verify = jwt.encode 
#iat guarda el moment en el que se guardo el token. { clave: valor }
#[] lista, sies un diccionario, se saca o busca la clave. 