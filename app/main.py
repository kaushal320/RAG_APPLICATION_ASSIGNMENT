from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import chat, ingest
from app.db import client
from app.services.vector_store import ensure_collection


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    client.admin.command("ping")
    ensure_collection()
    yield


app = FastAPI(title="RAG Backend", lifespan=lifespan)
app.include_router(ingest.router)
app.include_router(chat.router)
