from fastapi import FastAPI
from contextlib import asynccontextmanager
from db import init_db
from routers.message_router import router as messages_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

# Incluir las rutas
app.include_router(messages_router)
