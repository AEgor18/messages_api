from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from .database import engine, Base
from .routers import router as messages_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="Messages API",
    description="Простой REST API для управления сообщениями",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(messages_router)
