from typing import Optional
from pydantic import BaseModel, Field


class FlightAssistantUserInput(BaseModel):
    """
    Represents the raw input from the user to the flight assistant chatbot.
    """
    query: str = Field(..., description="The user's input message or request.")


class FlightMetadata(BaseModel):
    """
    Metadata fields collected during the flight booking conversation.
    All fields are optional, defaulting to None if not provided.
    """
    origin_city: Optional[str] = Field(None, alias="originCity", description="Name of the origin city.")
    destination_city: Optional[str] = Field(None, alias="destinationCity", description="Name of the destination city.")
    departure_date: Optional[str] = Field(None, alias="departureDate", description="Flight departure date (YYYY-MM-DD).")
    return_date: Optional[str] = Field(None, alias="returnDate", description="Flight return date (YYYY-MM-DD).")
    adults: Optional[str] = Field(None, alias="adults", description="Number of adults traveling.")
    children: Optional[str] = Field(None, alias="children", description="Number of children traveling.")
    infants: Optional[str] = Field(None, alias="infants", description="Number of infants traveling.")
    travel_class: Optional[str] = Field(
        None,
        alias="travelClass",
        description="Travel class (ECONOMY, PREMIUM_ECONOMY, BUSINESS, FIRST)."
    )
    non_stop: Optional[str] = Field(
        None,
        alias="nonStop",
        description="Whether the user wants non-stop flights only (true/false)."
    )
    max_price: Optional[str] = Field(
        None,
        alias="maxPrice",
        description="Maximum price for the flight (integer)."
    )

    class Config:
        validate_by_name = True


class FlightAssistantModelOutput(BaseModel):
    """
    Model output structure for the flight assistant chatbot.
    Contains the conversational response, collected metadata, and completion flag.
    """
    llm_response: Optional[str] = Field(
        None, alias="llmResponse", description="Conversational reply to the user."
    )
    metadata: Optional[FlightMetadata] = Field(
        None, alias="metadata", description="Collected flight booking fields."
    )
    completed_collection: Optional[bool] = Field(
        False,
        alias="completedCollection",
        description="Whether all required fields are collected."
    )

    class Config:
        validate_by_name = True
