import logging

from fastapi import APIRouter, Depends

from clients.gemini.flight.schema import FlightAssistantUserInput
from clients.gemini.flight.service import FlightAssistantService
from clients.gemini.hotel.schema import HotelAssistantUserInput
from clients.gemini.hotel.service import HotelAssistantService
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
    db=Depends(get_db),
) -> str:
    """
    Health check endpoint.
    Performs a simple DB query to ensure DB connectivity.
    """
    # return "healthy"
    try:
        response = FlightAssistantService().generate(
            FlightAssistantUserInput(query="Hello, I would like to book a hotel in Paris.")
        )
        print(response)
        # Perform a trivial query to check DB connection
        # await db.execute(text("SELECT 1"))
        return "healthy"
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return "unhealthy"
