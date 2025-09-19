from typing import Optional

from pydantic import BaseModel, Field


class TravelAssistantUserInput(BaseModel):
    query: str = Field(..., description="The user's raw input message or request.")


class TravelMetadata(BaseModel):
    # Hotel Booking Fields
    city: Optional[str] = Field(
        None, alias="city", description="Name of the city/location for hotel booking."
    )
    amenities: Optional[str] = Field(
        None, alias="amenities", description="Requested amenities (e.g., Swimming pool, spa)."
    )
    hotel_rating: Optional[str] = Field(
        None, alias="hotelRating", description="Desired hotel rating (1–5)."
    )
    number_of_adults_per_room: Optional[str] = Field(
        None, alias="numberOfAdultsPerRoom", description="Number of adults per room."
    )
    check_in_date: Optional[str] = Field(
        None, alias="checkInDate", description="Hotel check-in date (YYYY-MM-DD)."
    )
    check_out_date: Optional[str] = Field(
        None, alias="checkOutDate", description="Hotel check-out date (YYYY-MM-DD)."
    )
    country_of_residence: Optional[str] = Field(
        None,
        alias="countryOfResidence",
        description="User's country of residence (ISO 3166-1 code).",
    )
    room_quantity: Optional[str] = Field(
        None, alias="roomQuantity", description="Number of hotel rooms (must be ≥ 1)."
    )
    price_range: Optional[str] = Field(
        None, alias="priceRange", description="Preferred price range (e.g., 200-300)."
    )
    currency: Optional[str] = Field(
        None, alias="currency", description="Currency code (ISO 4217)."
    )
    board_type: Optional[str] = Field(
        None,
        alias="boardType",
        description="Board type (ROOM_ONLY, BREAKFAST, HALF_BOARD, FULL_BOARD, ALL_INCLUSIVE).",
    )
    best_rate_only: Optional[str] = Field(
        None, alias="bestRateOnly", description="Whether to show best rates only (true/false)."
    )

    # Flight Booking Fields
    origin_city: Optional[str] = Field(
        None, alias="originCity", description="Name of the origin city for flight booking."
    )
    destination_city: Optional[str] = Field(
        None,
        alias="destinationCity",
        description="Name of the destination city for flight booking.",
    )
    departure_date: Optional[str] = Field(
        None, alias="departureDate", description="Flight departure date (YYYY-MM-DD)."
    )
    return_date: Optional[str] = Field(
        None, alias="returnDate", description="Flight return date (YYYY-MM-DD)."
    )
    adults: Optional[str] = Field(None, alias="adults", description="Number of adult passengers.")
    children: Optional[str] = Field(
        None, alias="children", description="Number of child passengers."
    )
    infants: Optional[str] = Field(
        None, alias="infants", description="Number of infant passengers."
    )
    travel_class: Optional[str] = Field(
        None,
        alias="travelClass",
        description="Travel class (ECONOMY, PREMIUM_ECONOMY, BUSINESS, FIRST).",
    )
    non_stop: Optional[str] = Field(
        None, alias="nonStop", description="Whether flight should be non-stop (true/false)."
    )
    max_price: Optional[str] = Field(
        None, alias="maxPrice", description="Maximum price for flight tickets."
    )

    class Config:
        validate_by_name = True  # allow using snake_case when instantiating


class TravelAssistantModelOutput(BaseModel):
    llm_response: str = Field(
        ..., alias="llmResponse", description="Conversational reply to the user."
    )
    metadata: Optional[TravelMetadata] = Field(
        None,
        alias="metadata",
        description="Collected travel booking fields (hotel and/or flight).",
    )
    completed_collection: Optional[bool] = Field(
        False,
        alias="completedCollection",
        description="Whether all required fields for the chosen flow are collected.",
    )

    class Config:
        validate_by_name = True
