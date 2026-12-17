from contextlib import asynccontextmanager
import os

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import uvicorn

import models
from models.routes import api_router, auth_router, game_router, main_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    os.makedirs("instance", exist_ok=True)
    models.Base.metadata.create_all(bind=models.engine)
    yield


app = FastAPI(title="Limitless", lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(main_router)
app.include_router(auth_router)
app.include_router(game_router)
app.include_router(api_router)


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
