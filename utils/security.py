from config.client import ConfigClient


# Function to get credentials from env (can be made async if needed)
def get_superuser_credentials() -> tuple[str, str]:
    """
    Retrieve superuser credentials from environment variables.
    This is used for basic authentication in the admin interface.
    """
    return (
        ConfigClient.get_property(key="SUPERUSER_USERNAME", section="CREDENTIALS"),
        ConfigClient.get_property(key="SUPERUSER_PASSWORD", section="CREDENTIALS"),
    )
