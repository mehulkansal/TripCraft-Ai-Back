from typing import List, Optional

from pydantic import BaseModel, Field


class GeoCode(BaseModel):
    latitude: float = Field(..., alias="latitude", description="Latitude of the hotel location")
    longitude: float = Field(
        ..., alias="longitude", description="Longitude of the hotel location"
    )

    class Config:
        validate_by_name = True


class Address(BaseModel):
    country_code: str = Field(
        ..., alias="countryCode", description="ISO country code of the hotel"
    )

    class Config:
        validate_by_name = True


class Distance(BaseModel):
    value: float = Field(..., alias="value", description="Distance from the given coordinates")
    unit: str = Field(..., alias="unit", description="Unit of distance (KM or MILE)")

    class Config:
        validate_by_name = True


class HotelItem(BaseModel):
    chain_code: str = Field(..., alias="chainCode", description="Hotel chain code (2-character)")
    iata_code: Optional[str] = Field(
        None, alias="iataCode", description="IATA code of the nearest airport/city"
    )
    dupe_id: int = Field(
        ..., alias="dupeId", description="Unique identifier for duplicate management"
    )
    name: str = Field(..., alias="name", description="Hotel name")
    hotel_id: str = Field(
        ..., alias="hotelId", description="Unique hotel identifier in Amadeus system"
    )
    geo_code: GeoCode = Field(
        ..., alias="geoCode", description="Geographical coordinates of the hotel"
    )
    address: Optional[Address] = Field(None, alias="address", description="Hotel address details")
    distance: Distance = Field(..., alias="distance", description="Distance information")

    class Config:
        validate_by_name = True


class MetaLinks(BaseModel):
    self_link: str = Field(..., alias="self", description="Link to the current result set")

    class Config:
        validate_by_name = True


class Meta(BaseModel):
    count: int = Field(..., alias="count", description="Number of hotels returned")
    links: MetaLinks = Field(..., alias="links", description="Metadata links")

    class Config:
        validate_by_name = True


class HotelsByGeocodeResponse(BaseModel):
    data: List[HotelItem] = Field(
        ..., alias="data", description="List of hotels matching the criteria"
    )
    meta: Meta = Field(..., alias="meta", description="Metadata about the search result")

    class Config:
        validate_by_name = True


class HotelsByGeocodeQuery(BaseModel):
    latitude: float = Field(..., alias="latitude", description="Latitude of the search point")
    longitude: float = Field(..., alias="longitude", description="Longitude of the search point")
    radius: Optional[int] = Field(5, alias="radius", description="Radius in KM/MILE (default 5)")
    radius_unit: Optional[str] = Field(
        "KM", alias="radiusUnit", description="Unit for radius: KM or MILE"
    )
    chain_codes: Optional[List[str]] = Field(
        None, alias="chainCodes", description="Filter hotels by chain codes"
    )
    amenities: Optional[List[str]] = Field(
        None, alias="amenities", description="Filter hotels by amenities"
    )
    ratings: Optional[List[str]] = Field(
        None, alias="ratings", description="Filter hotels by star rating"
    )
    hotel_source: Optional[str] = Field(
        "ALL", alias="hotelSource", description="Hotel source: BEDBANK, DIRECTCHAIN, or ALL"
    )

    class Config:
        validate_by_name = True
