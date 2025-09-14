import logging
from typing import Dict, Optional

import requests

from exception.client_exception import ServiceClientError

logger = logging.getLogger(__name__)


class AmadeusClient:
    """
    Low-level client for communicating with Amadeus API endpoints.
    Handles POST requests with form data and error handling.
    """

    def __init__(self, url: str, headers: Optional[Dict[str, str]] = None):
        self.url = url
        self.headers = headers or {}

    def post(self, data: dict, is_form_data: bool = True):
        try:
            if is_form_data:
                response = requests.post(self.url, headers=self.headers, data=data)
            else:
                response = requests.post(self.url, headers=self.headers, json=data)

            if response.status_code == 200:
                logger.info(f"Request successful: {response.json()}")
            else:
                logger.error(f"Request failed [{response.status_code}]: {response.text}")
                raise ServiceClientError(
                    error_code=response.status_code,
                    error_message="Amadeus API request failed",
                    error=response.text,
                    status_code=response.status_code,
                )

            return response.json()
        except requests.RequestException as e:
            logger.error(f"Exception while calling Amadeus API: {str(e)}")
            raise ServiceClientError(
                error_code=500,
                error_message="Exception occurred during Amadeus API request",
                error=str(e),
                status_code=500,
            ) from e

    def get(self):
        try:
            response = requests.get(self.url, headers=self.headers)

            if response.status_code == 200:
                logger.info(f"GET successful: {response.json()}")
            else:
                logger.error(f"GET failed [{response.status_code}]: {response.text}")
                raise ServiceClientError(
                    error_code=response.status_code,
                    error_message="Amadeus API GET failed",
                    error=response.text,
                    status_code=response.status_code,
                )

            return response.json()
        except requests.RequestException as e:
            logger.error(f"Exception while calling Amadeus API GET: {str(e)}")
            raise ServiceClientError(
                error_code=500,
                error_message="Exception occurred during Amadeus API GET request",
                error=str(e),
                status_code=500,
            ) from e
