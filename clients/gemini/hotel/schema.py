from typing import Optional
from pydantic import BaseModel, Field


class HotelAssistantUserInput(BaseModel):
    """
    Represents the raw input from the user to the hotel assistant chatbot.
    """
    query: str = Field(..., description="The user's input message or request.")


class HotelMetadata(BaseModel):
    """
    Metadata fields collected during the hotel booking conversation.
    All fields are optional.
    """
    city: Optional[str] = Field(None, alias="city", description="Name of the city/location for hotel booking.")
    amenities: Optional[str] = Field(None, alias="amenities", description="Requested amenities (e.g., Swimming pool, spa).")
    hotel_rating: Optional[str] = Field(None, alias="hotelRating", description="Desired hotel rating (1–5).")
    number_of_adults_per_room: Optional[str] = Field(None, alias="numberOfAdultsPerRoom", description="Number of adults per room.")
    check_in_date: Optional[str] = Field(None, alias="checkInDate", description="Hotel check-in date (YYYY-MM-DD).")
    check_out_date: Optional[str] = Field(None, alias="checkOutDate", description="Hotel check-out date (YYYY-MM-DD).")
    country_of_residence: Optional[str] = Field(None, alias="countryOfResidence", description="User's country of residence (ISO 3166-1 code).")
    room_quantity: Optional[str] = Field(None, alias="roomQuantity", description="Number of hotel rooms (must be ≥ 1).")
    price_range: Optional[str] = Field(None, alias="priceRange", description="Preferred price range (e.g., 200-300).")
    currency: Optional[str] = Field(None, alias="currency", description="Currency code (ISO 4217).")
    board_type: Optional[str] = Field(None, alias="boardType", description="Board type (ROOM_ONLY, BREAKFAST, HALF_BOARD, FULL_BOARD, ALL_INCLUSIVE).")
    best_rate_only: Optional[str] = Field(None, alias="bestRateOnly", description="Whether to show best rates only (true/false).")

    class Config:
        validate_by_name = True


class HotelAssistantModelOutput(BaseModel):
    """
    Model output structure for the hotel assistant chatbot.
    Contains the conversational response, collected metadata, and completion flag.
    """
    llm_response: Optional[str] = Field(None, alias="llmResponse", description="Conversational reply to the user.")
    metadata: Optional[HotelMetadata] = Field(None, alias="metadata", description="Collected hotel booking fields.")
    completed_collection: Optional[bool] = Field(False, alias="completedCollection", description="Whether all required fields are collected.")

    class Config:
        validate_by_name = True
