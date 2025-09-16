from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import get_settings


@asynccontextmanager
def lifespan(app: FastAPI):
    # TODO: wire up Firestore, Vertex AI, Document AI clients here.
    yield
    # Add graceful shutdown logic when clients are introduced.


def create_app() -> FastAPI:
    settings = get_settings()

    application = FastAPI(title=settings.project_name, lifespan=lifespan)

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.get("/health", tags=["Health"])
    async def health_check() -> dict[str, str]:
        return {"status": "ok"}

    return application


app = create_app()
