import logging
from datetime import datetime, timedelta, timezone
from typing import Any, Union

from fastapi import HTTPException, status
from jose import ExpiredSignatureError, JWTError, jwt

from config.client import ConfigClient
from schema.token import TokenPair, TokenPayload

logger = logging.getLogger(__name__)


class JWTUtil:
    _SECRET_KEY = ConfigClient.get_property("SECRET_KEY", section="AUTH")
    _REFRESH_SECRET_KEY = ConfigClient.get_property("REFRESH_SECRET_KEY", section="AUTH")
    _ALGORITHM = ConfigClient.get_property("ALGORITHM", section="AUTH")
    _ISSUER = ConfigClient.get_property("ISSUER", section="AUTH")
    _AUDIENCE = ConfigClient.get_property("AUDIENCE", section="AUTH")
    _ACCESS_TOKEN_EXPIRE_MINUTES = int(
        ConfigClient.get_property("ACCESS_TOKEN_EXPIRE_MINUTES", section="AUTH")
    )
    _REFRESH_TOKEN_EXPIRE_MINUTES = int(
        ConfigClient.get_property("REFRESH_TOKEN_EXPIRE_MINUTES", section="AUTH")
    )

    @classmethod
    def create_token_pair(cls, subject: Union[str, Any], roles: list[str] = None) -> TokenPair:
        """Generate both access and refresh tokens"""
        access_token = cls._create_token(
            secret_key=cls._SECRET_KEY,
            subject=subject,
            expires_minutes=cls._ACCESS_TOKEN_EXPIRE_MINUTES,
            roles=roles,
        )
        refresh_token = cls._create_token(
            secret_key=cls._REFRESH_SECRET_KEY,
            subject=subject,
            expires_minutes=cls._REFRESH_TOKEN_EXPIRE_MINUTES,
            roles=roles,
        )
        logger.info("Generated access and refresh tokens for subject=%s", subject)
        return TokenPair(access_token=access_token, refresh_token=refresh_token)

    @classmethod
    def _create_token(
        cls,
        secret_key: str,
        subject: Union[str, Any],
        expires_minutes: int,
        roles: list[str] = None,
    ) -> str:
        now = datetime.now(timezone.utc)
        expire = now + timedelta(minutes=expires_minutes)
        payload = {
            "sub": str(subject),
            "exp": expire,
            "iat": now,
            "iss": cls._ISSUER,
            "aud": cls._AUDIENCE,
            "roles": roles or [],
        }
        try:
            return jwt.encode(payload, secret_key, algorithm=cls._ALGORITHM)
        except Exception as e:
            logger.error("Failed to create JWT: %s", str(e))
            raise

    @classmethod
    def verify_access_token(cls, token: str) -> TokenPayload:
        """Validate access token"""
        return cls._verify_token(token, cls._SECRET_KEY)

    @classmethod
    def verify_refresh_token(cls, token: str) -> TokenPayload:
        """Validate refresh token"""
        return cls._verify_token(token, cls._REFRESH_SECRET_KEY)

    @classmethod
    def _verify_token(cls, token: str, secret_key: str) -> TokenPayload:
        try:
            payload = jwt.decode(
                token,
                secret_key,
                algorithms=[cls._ALGORITHM],
                audience=cls._AUDIENCE,
                issuer=cls._ISSUER,
                options={"verify_exp": True},
            )
            validated = TokenPayload(**payload)
            logger.info("Token verified successfully for sub=%s", validated.sub)
            return validated
        except ExpiredSignatureError as e:
            logger.warning("Expired token for secret_key=%s", secret_key[:5])
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired"
            ) from e
        except JWTError as e:
            logger.warning("Invalid token: %s", str(e))
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            ) from e
