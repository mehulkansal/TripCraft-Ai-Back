import logging

from fastapi import APIRouter, Depends
from sqlalchemy import text

from db.session import get_db
from utils.jwt import JWTUtil

logger: logging.Logger = logging.getLogger(__name__)

router: APIRouter = APIRouter(
    prefix="/api/v1",
    tags=["Authentication"],
)


@router.get(
    path="/login",
    status_code=200,
    summary="User login",
    description="Authenticate a user and return a JWT token.",
)
async def user_login(
):
    """
    User login endpoint.
    Authenticates a user and returns a JWT token.
    """
    # tokens = JWTUtil.create_token_pair(subject=user.id, roles=user.roles)

    # logger.info("User logged in successfully: user_id=%s", user.id)
    # return tokens
    pass
