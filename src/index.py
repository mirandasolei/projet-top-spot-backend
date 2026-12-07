from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import create_app
from persistence.mariadb.data_source import engine, initialize, session_factory
from persistence.mariadb.seed import seed


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    await initialize()
    await seed(session_factory)
    yield
    await engine.dispose()


app = create_app(lifespan)
