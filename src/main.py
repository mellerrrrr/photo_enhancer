import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn

from src.core.config import Config
from src.core.database import init_db, periodic_cleanup
from src.api.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    cleaner_task = asyncio.create_task(periodic_cleanup())
    yield
    cleaner_task.cancel()

app = FastAPI(title="Photo Processing API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

if Config.FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(Config.FRONTEND_DIR), html=True), name="frontend")

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)