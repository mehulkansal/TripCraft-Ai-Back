from typing import Optional
from pydantic import BaseModel, Field


class TravelMetadata(BaseModel):
    # Hotel Booking Fields
    city: Optional[str] = Field(None, alias="city")
    amenities: Optional[str] = Field(None, alias="amenities")
    hotel_rating: Optional[str] = Field(None, alias="hotelRating")
    number_of_adults_per_room: Optional[str] = Field(None, alias="numberOfAdultsPerRoom")
    check_in_date: Optional[str] = Field(None, alias="checkInDate")
    check_out_date: Optional[str] = Field(None, alias="checkOutDate")
    country_of_residence: Optional[str] = Field(None, alias="countryOfResidence")
    room_quantity: Optional[str] = Field(None, alias="roomQuantity")
    price_range: Optional[str] = Field(None, alias="priceRange")
    currency: Optional[str] = Field(None, alias="currency")
    board_type: Optional[str] = Field(None, alias="boardType")
    best_rate_only: Optional[str] = Field(None, alias="bestRateOnly")

    # Flight Booking Fields
    origin_city: Optional[str] = Field(None, alias="originCity")
    destination_city: Optional[str] = Field(None, alias="destinationCity")
    departure_date: Optional[str] = Field(None, alias="departureDate")
    return_date: Optional[str] = Field(None, alias="returnDate")
    adults: Optional[str] = Field(None, alias="adults")
    children: Optional[str] = Field(None, alias="children")
    infants: Optional[str] = Field(None, alias="infants")
    travel_class: Optional[str] = Field(None, alias="travelClass")
    non_stop: Optional[str] = Field(None, alias="nonStop")
    max_price: Optional[str] = Field(None, alias="maxPrice")

    class Config:
        validate_by_name = True


class TravelAssistantUserInput(BaseModel):
    query: str = Field(..., description="The user's raw input message or request.")
    previous_metadata: Optional[TravelMetadata] = Field(
        None, description="The previously collected metadata state."
    )


class TravelAssistantModelOutput(BaseModel):
    llm_response: str = Field(..., alias="llmResponse")
    metadata: Optional[TravelMetadata] = Field(None, alias="metadata")
    completed_collection: Optional[bool] = Field(
        False, alias="completedCollection"
    )

    class Config:
        validate_by_name = True
