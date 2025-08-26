import secrets

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials, HTTPBearer

from utils.security import get_superuser_credentials

security = HTTPBasic()
# Create the Bearer token security scheme
bearer_security = HTTPBearer(
    scheme_name="Bearer Authentication",
    description="Enter your Bearer token in the format: Bearer <token>",
)


async def get_superuser(
    credentials: HTTPBasicCredentials = Depends(security),  # noqa: B008
) -> str:
    """
    Verify that the provided HTTP Basic credentials belong to a superuser.

    This function retrieves the superuser credentials from the environment (or configuration)
    using `get_superuser_credentials`. It then performs a constant-time comparison of the provided
    username and password with the expected superuser credentials to prevent timing attacks.

    Args:
        credentials (HTTPBasicCredentials): The HTTP Basic credentials provided in the request.

    Returns:
        str: The username if the credentials are valid.

    Raises:
        HTTPException: If either the username or password does not match the expected superuser credentials,
        a 401 Unauthorized error is raised with a WWW-Authenticate header.
    """
    # Retrieve expected superuser credentials from config or environment variables.
    env_user, env_pass = get_superuser_credentials()

    # Perform a constant-time comparison for the username to prevent timing attacks.
    correct_username = secrets.compare_digest(credentials.username, env_user)

    # Perform a constant-time comparison for the password to prevent timing attacks.
    correct_password = secrets.compare_digest(credentials.password, env_pass)

    # If either the username or password is incorrect, raise a 401 Unauthorized HTTP exception.
    if not (correct_username and correct_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin credentials",
            headers={"WWW-Authenticate": "Basic"},
        )

    # Return the username if the credentials are verified successfully.
    return credentials.username
