from typing import List, Optional

from pydantic import BaseModel, Field


class RateFamilyEstimated(BaseModel):
    code: Optional[str] = Field(None, alias="code", description="Rate family code")
    type: Optional[str] = Field(None, alias="type", description="Rate family type")

    class Config:
        validate_by_name = True


class RoomDescription(BaseModel):
    text: Optional[str] = Field(None, alias="text", description="Room description")
    lang: Optional[str] = Field(None, alias="lang", description="Language code")

    class Config:
        validate_by_name = True


class RoomTypeEstimated(BaseModel):
    category: Optional[str] = Field(None, alias="category", description="Room category")
    beds: Optional[int] = Field(None, alias="beds", description="Number of beds")
    bed_type: Optional[str] = Field(
        None, alias="bedType", description="Type of bed (e.g. DOUBLE)"
    )

    class Config:
        validate_by_name = True


class Room(BaseModel):
    type: Optional[str] = Field(None, alias="type", description="Room type code")
    type_estimated: Optional[RoomTypeEstimated] = Field(None, alias="typeEstimated")
    description: Optional[RoomDescription] = Field(None, alias="description")

    class Config:
        validate_by_name = True


class PriceVariationChange(BaseModel):
    start_date: Optional[str] = Field(None, alias="startDate")
    end_date: Optional[str] = Field(None, alias="endDate")
    base: Optional[str] = Field(None, alias="base")
    total: Optional[str] = Field(None, alias="total")

    class Config:
        validate_by_name = True


class PriceVariationAverage(BaseModel):
    base: Optional[str] = Field(None, alias="base", description="Average base price per night")

    class Config:
        validate_by_name = True


class PriceVariations(BaseModel):
    average: Optional[PriceVariationAverage] = Field(None, alias="average")
    changes: Optional[List[PriceVariationChange]] = Field(None, alias="changes")

    class Config:
        validate_by_name = True


class Price(BaseModel):
    currency: Optional[str] = Field(None, alias="currency")
    base: Optional[str] = Field(None, alias="base")
    total: Optional[str] = Field(None, alias="total")
    variations: Optional[PriceVariations] = Field(None, alias="variations")

    class Config:
        validate_by_name = True


class CancellationPolicyDescription(BaseModel):
    text: Optional[str] = Field(None, alias="text")

    class Config:
        validate_by_name = True


class CancellationPolicy(BaseModel):
    description: Optional[CancellationPolicyDescription] = Field(None, alias="description")
    type: Optional[str] = Field(None, alias="type")

    class Config:
        validate_by_name = True


class Policies(BaseModel):
    payment_type: Optional[str] = Field(None, alias="paymentType")
    cancellation: Optional[CancellationPolicy] = Field(None, alias="cancellation")

    class Config:
        validate_by_name = True


class Offer(BaseModel):
    id: Optional[str] = Field(None, alias="id")
    check_in_date: Optional[str] = Field(None, alias="checkInDate")
    check_out_date: Optional[str] = Field(None, alias="checkOutDate")
    rate_code: Optional[str] = Field(None, alias="rateCode")
    rate_family_estimated: Optional[RateFamilyEstimated] = Field(
        None, alias="rateFamilyEstimated"
    )
    room: Optional[Room] = Field(None, alias="room")
    guests: Optional[dict] = Field(None, alias="guests")
    price: Optional[Price] = Field(None, alias="price")
    policies: Optional[Policies] = Field(None, alias="policies")
    self_link: Optional[str] = Field(None, alias="self")

    class Config:
        validate_by_name = True


class HotelInfo(BaseModel):
    type: Optional[str] = Field(None, alias="type")
    hotel_id: Optional[str] = Field(None, alias="hotelId")
    chain_code: Optional[str] = Field(None, alias="chainCode")
    dupe_id: Optional[str] = Field(None, alias="dupeId")
    name: Optional[str] = Field(None, alias="name")
    city_code: Optional[str] = Field(None, alias="cityCode")
    latitude: Optional[float] = Field(None, alias="latitude")
    longitude: Optional[float] = Field(None, alias="longitude")

    class Config:
        validate_by_name = True


class HotelOfferItem(BaseModel):
    type: Optional[str] = Field(None, alias="type")
    hotel: Optional[HotelInfo] = Field(None, alias="hotel")
    available: Optional[bool] = Field(None, alias="available")
    offers: Optional[List[Offer]] = Field(None, alias="offers")
    self_link: Optional[str] = Field(None, alias="self")

    class Config:
        validate_by_name = True


class HotelOffersResponse(BaseModel):
    data: Optional[List[HotelOfferItem]] = Field(None, alias="data")

    class Config:
        validate_by_name = True


class HotelOffersQuery(BaseModel):
    hotel_ids: Optional[List[str]] = Field(None, alias="hotelIds")
    adults: Optional[int] = Field(None, alias="adults")
    check_in_date: Optional[str] = Field(None, alias="checkInDate")
    check_out_date: Optional[str] = Field(None, alias="checkOutDate")
    room_quantity: Optional[int] = Field(None, alias="roomQuantity")
    payment_policy: Optional[str] = Field(None, alias="paymentPolicy")
    best_rate_only: Optional[bool] = Field(None, alias="bestRateOnly")

    class Config:
        validate_by_name = True
