from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from app.routers import router
from app.services.db import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    print("startup event")
    create_db_and_tables()
    yield
    print("shutdown event")


# Application instance
app: FastAPI = FastAPI(lifespan=lifespan)

# Routing
app.include_router(router)
