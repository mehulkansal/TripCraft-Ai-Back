from typing import Optional

from pydantic import BaseModel, Field


class AmadeusTokenRequest(BaseModel):
    """
    Represents the request payload for Amadeus OAuth2 token API.
    """

    grant_type: Optional[str] = Field(
        "client_credentials",
        description="OAuth2 grant type. Always 'client_credentials' for machine-to-machine authentication.",
    )
    client_id: str = Field(
        ..., description="Public client identifier issued by Amadeus Developer portal."
    )
    client_secret: str = Field(
        ..., description="Private client secret issued by Amadeus Developer portal."
    )


class AmadeusTokenResponse(BaseModel):
    """
    Represents the response payload returned by Amadeus OAuth2 token API.
    """

    type: str = Field(
        ..., description="Type of the returned object, typically 'amadeusOAuth2Token'."
    )
    username: str = Field(
        ..., description="Username of the developer account associated with the credentials."
    )
    application_name: str = Field(
        ..., description="Name of the registered application in Amadeus Developer portal."
    )
    client_id: str = Field(
        ..., description="Client identifier used for authentication (echoed back)."
    )
    token_type: str = Field(..., description="Type of token returned. Typically 'Bearer'.")
    access_token: str = Field(
        ...,
        description="The actual OAuth2 access token string to be used for authenticated API calls.",
    )
    expires_in: int = Field(
        ..., description="Token validity period in seconds. Typically 1799 (30 minutes)."
    )
    state: str = Field(
        ..., description="State of the token request, usually 'approved' when successful."
    )
    scope: Optional[str] = Field(
        default="", description="Granted scopes for the token (may be empty)."
    )
