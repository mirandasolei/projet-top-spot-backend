#TypeORM = SQLAlchemy


from sqlalchemy import Enum
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from domain.entity import Entity
#from domain.category import Entity

from typing import Self 

import uuid
import bcrypt 
from enum import StrEnum

class UserRole(StrEnum):
    contributor = "contributor"
    moderator = "moderator"


class User(Entity):
    __tablename__ = "user"

    _password_hash: Mapped[str] = mapped_column("_password_hash",String(100))
    #hash pasword is str not enum, and not unique, cuz users can may have the same password

    role: Mapped[str] = mapped_column(Enum(UserRole))
    #not unique cuz more than 1 user can have the same role

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    nickname: Mapped[str] = mapped_column(String(40),unique=True)
    email: Mapped[str] = mapped_column(String(100), unique=True)



    @classmethod
    def register(cls, email: 
        str, nickname: str, plain_password: str, role: UserRole) -> Self:
        #create a new user that does not exist yet 

    #hash the password, parte de la libreria bcrypt, para asegurarla. 
        _password_hash = bcrypt.hashpw(plain_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        return cls(
         email = email,
        nickname = nickname,
        _password_hash = _password_hash,
        role = role
        )

    def verify(self, plain_password: str) -> bool:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            self._password_hash.encode("utf-8"),
        )
    

 #verifyPassword(plain_Password: string): Promise<boolean> {
 #return Bun.password.verify(plain_Password, this.passwordHash);
 #}
#}

