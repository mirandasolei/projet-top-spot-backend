from sqlalchemy import Enum
from sqlalchemy import (String, Boolean, ForeignKey, Numeric, Text, func )
from sqlalchemy.orm import (Mapped, mapped_column, relationship)
from datetime import datetime
from sqlalchemy import DateTime

from domain.entity import Entity


from typing import Self 
from domain.category import Category
from domain.user import User


import uuid
import bcrypt 
from enum import StrEnum


class PlaceStatus(StrEnum):
    NEW = "NEW"
    CONFIRMED = "CONFIRMED"
    ARCHIVED = "ARCHIVED"
    REJECTED = "REJECTED"

#valores no fijos

class Place(Entity):
    __tablename__ = "place"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    name: Mapped[str] = mapped_column(String(100))
    tips: Mapped[str] = mapped_column(Text, default="")
    photo_path: Mapped[str] = mapped_column(String(255))
    latitude: Mapped[float] = mapped_column(Numeric(9, 6, asdecimal=False))
    longitude: Mapped[float] = mapped_column(Numeric(9, 6, asdecimal=False))
    has_wifi: Mapped[bool] = mapped_column(Boolean)
    has_power_outlets: Mapped[bool] = mapped_column(Boolean)

    status: Mapped[PlaceStatus] = mapped_column(
        Enum(PlaceStatus), default=PlaceStatus.NEW)

    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now()
            )

    author_id: Mapped[str] = mapped_column(ForeignKey("user.id"), nullable=False)
    author: Mapped[User] = relationship(lazy="raise")

    category_id: Mapped[int] = mapped_column(ForeignKey("category.id"), nullable=False)
    category: Mapped[Category] = relationship(lazy="raise")

#DateTime es el tipo de columna de SQLAlchemy,datetime tipo python