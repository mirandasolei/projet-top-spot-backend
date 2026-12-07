import os

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine


from domain.category import Category
from domain.entity import Entity
from domain.user import User
from domain.place import Place 

ENTITIES = [Category, User]
ENTITIES: list[type[Entity]] = [Category]

engine = create_async_engine(
    URL.create(
        "mysql+aiomysql",
        host=os.environ.get("DB_HOST"),
        port=int(os.environ.get("DB_PORT", "3306")),
        username=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        query={"charset": "utf8mb4"},
    ),
    pool_pre_ping=True,
)

session_factory = async_sessionmaker(engine, expire_on_commit=False)


async def initialize() -> None:
    if os.environ.get("APP_ENV") == "production":
        return
    async with engine.begin() as connection:
        await connection.run_sync(Entity.metadata.create_all)

ENTITIES: list[type[Entity]] = [Category, User, Place]
#sirve para registrar entidades en sqlalchemy y avisarle que tablas se deben crear en MariaDB
