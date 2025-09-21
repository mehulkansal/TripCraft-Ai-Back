import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

from alembic import command  # type: ignore[attr-defined]
from alembic.config import Config
from config.client import ConfigClient
from controller import api, auth,travel
from exception.app_exception import AppError
from logger.config import setup_logging
from logger.middleware import LoggingMiddleware
from utils.exception_handler import (
    app_exception_handler,
    generic_exception_handler,
    http_exception_handler,
    validation_exception_handler,
)

logger = logging.getLogger(__name__)


def run_migrations() -> None:
    logger.info("Running DB migrations...!")
    alembic_cfg = Config("alembic.ini")
    command.upgrade(alembic_cfg, "head")


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    ConfigClient.load_config()
    setup_logging()
    # run_migrations() # Uncomment this line to run migrations on startup
    # await sqs_poller.start()
    yield
    # await sqs_poller.stop()


app = FastAPI(
    title=ConfigClient.get_property("APP_NAME"),
    description=ConfigClient.get_property("APP_DESCRIPTION"),
    version=ConfigClient.get_property("APP_VERSION"),
    openapi_url=ConfigClient.get_property("OPENAPI_URL"),
    docs_url=ConfigClient.get_property("DOCS_URL"),
    redoc_url=ConfigClient.get_property("REDOC_URL"),
    lifespan=lifespan,
)

# Add middleware for logging
app.add_middleware(LoggingMiddleware)

# Add middleware for CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add exception handlers
app.add_exception_handler(AppError, app_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Include the API router
app.include_router(api.router)
app.include_router(auth.router)
app.include_router(travel.router)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="localhost",
        port=8000,
        workers=int(ConfigClient.get_property("WORKERS")),
    )
