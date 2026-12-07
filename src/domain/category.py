from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from domain.entity import Entity


class Category(Entity):
    __tablename__ = "category"

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    icon: Mapped[str] = mapped_column(String(100))


#mapped_column se usa para decirle como hacer/organizar la columna en el BDD. 
#__tablename__ se usa para nombrar a la tabla. 
#primary_key=True se usa para indicar la llave primaria (y auto-incrementa).



