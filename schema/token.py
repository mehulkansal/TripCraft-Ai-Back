from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class TokenPayload(BaseModel):
    sub: str = Field(..., description="Subject (usually user identifier)")
    exp: datetime = Field(..., description="Expiration time (UTC)")
    iat: datetime = Field(..., description="Issued at time (UTC)")
    iss: str = Field(..., description="Issuer of the token")
    aud: str = Field(..., description="Audience for which the token is intended")
    roles: Optional[List[str]] = Field(
        default_factory=list, description="List of user roles or permissions"
    )


class TokenPair(BaseModel):
    access_token: str = Field(..., description="JWT access token")
    refresh_token: str = Field(..., description="JWT refresh token")
    token_type: str = Field("bearer", description="Token type (usually 'bearer')")
