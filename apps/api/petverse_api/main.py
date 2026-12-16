from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from petverse_api.config import get_settings
from petverse_api.database import get_database
from petverse_api.routes import router as api_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    db = get_database()
    await db.create_all()
    yield
    await db.close()


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title="PETVERSE API", version="0.1.0", lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins.split(","),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router)

    @app.get("/")
    async def root():
        return {"service": "petverse-api", "version": "0.1.0", "status": "running"}

    return app


app = create_app()