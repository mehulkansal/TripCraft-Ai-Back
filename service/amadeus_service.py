from typing import Dict
from urllib.parse import urlencode

from clients.amadeus_client import AmadeusClient
from config.client import ConfigClient
from schema.external.amadeus_auth import AmadeusTokenRequest, AmadeusTokenResponse
from schema.external.amadeus_hotels import HotelsByGeocodeQuery, HotelsByGeocodeResponse
from schema.external.amadeus_offers import HotelOffersQuery, HotelOffersResponse


class AmadeusService:
    @staticmethod
    def get_access_token() -> AmadeusTokenResponse:
        url = (
            f"{ConfigClient.get_property("BASE_URL", section="AMADEUS")}/v1/security/oauth2/token"
        )
        headers = {"Content-Type": "application/x-www-form-urlencoded"}

        request_payload = AmadeusTokenRequest(
            client_id=ConfigClient.get_property("API_KEY", section="AMADEUS"),
            client_secret=ConfigClient.get_property("API_SECRET", section="AMADEUS"),
        )

        client = AmadeusClient(url=url, headers=headers)
        response_json = client.post(data=request_payload.dict(), is_form_data=True)
        return AmadeusTokenResponse(**response_json)

    @staticmethod
    def get_hotels_by_geocode(query: HotelsByGeocodeQuery) -> HotelsByGeocodeResponse:
        """
        Fetch hotels by latitude & longitude using Amadeus API.
        Automatically retrieves a fresh access token before making the call.
        """
        token_response = AmadeusService.get_access_token()

        base_url = ConfigClient.get_property("BASE_URL", section="AMADEUS")
        endpoint = f"{base_url}/v1/reference-data/locations/hotels/by-geocode"

        query_params: Dict[str, str] = query.dict(by_alias=True, exclude_none=True)
        url = f"{endpoint}?{urlencode(query_params, doseq=True)}"

        headers = {
            "Authorization": f"Bearer {token_response.access_token}",
            "Accept": "application/vnd.amadeus+json",
        }

        client = AmadeusClient(url=url, headers=headers)
        response_json = client.get()

        return HotelsByGeocodeResponse(**response_json)

    @staticmethod
    def get_hotel_offers(query: HotelOffersQuery) -> HotelOffersResponse:
        """
        Fetch hotel offers for a list of hotelIds using Amadeus API.
        """
        token_response = AmadeusService.get_access_token()

        base_url = ConfigClient.get_property("BASE_URL", section="AMADEUS")
        endpoint = f"{base_url}/v3/shopping/hotel-offers"
        query_params = query.dict(by_alias=True, exclude_none=True)
        url = f"{endpoint}?{urlencode(query_params, doseq=True)}"

        headers = {
            "Authorization": f"Bearer {token_response.access_token}",
            "Accept": "application/vnd.amadeus+json",
        }

        client = AmadeusClient(url=url, headers=headers)
        response_json = client.get()

        return HotelOffersResponse(**response_json)
