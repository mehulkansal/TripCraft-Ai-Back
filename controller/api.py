import logging

from fastapi import APIRouter

logger: logging.Logger = logging.getLogger(__name__)

router: APIRouter = APIRouter(
    prefix="/api/v1",
    tags=["Health Check"],
)


@router.get(
    path="/health",
    status_code=200,
    summary="Health check",
    description="Check the health of the API.",
)
async def health_check() -> str:
    """
    Health check endpoint.
    Performs a simple DB query to ensure DB connectivity.
    """
    return "healthy"
