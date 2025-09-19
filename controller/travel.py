import logging
from fastapi import APIRouter
from clients.gemini.combine.schema import (
    TravelAssistantUserInput,
    TravelAssistantModelOutput,
)
from clients.gemini.combine.service import TravelAssistantService

logger: logging.Logger = logging.getLogger(__name__)

router: APIRouter = APIRouter(
    prefix="/api/v1/travel-assistant",
    tags=["Travel Assistant"],
)


@router.post(
    path="/chat",
    response_model=TravelAssistantModelOutput,
    summary="Travel Assistant Chat",
    description=(
        "This endpoint interacts with the AI travel planning assistant. "
        "Send a user query and receive a conversational reply along with structured metadata."
    ),
)
async def travel_assistant_chat(
    request: TravelAssistantUserInput,
) -> TravelAssistantModelOutput:
    """
    Travel Assistant AI chat endpoint.

    Accepts a user query and returns:
    - llmResponse: AI's conversational reply
    - metadata: Collected travel fields (hotel + flight)
    - completedCollection: Whether all required fields are gathered
    """
    try:
        response = TravelAssistantService().generate(request)
        return response
    except Exception as e:
        logger.error(f"Travel assistant chat failed: {e}")
        raise
