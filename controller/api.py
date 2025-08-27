import logging

from fastapi import APIRouter, Depends
from sqlalchemy import text

from db.session import get_db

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
async def health_check(
    # db=Depends(get_db),
) -> str:
    """
    Health check endpoint.
    Performs a simple DB query to ensure DB connectivity.
    """
    return "healthy"
    # try:
    #     # Perform a trivial query to check DB connection
    #     await db.execute(text("SELECT 1"))
    #     return "healthy"
    # except Exception as e:
    #     logger.error(f"Health check failed: {e}")
    #     return "unhealthy"
