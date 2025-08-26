from typing import Any, Union


class AppError(Exception):
    """
    Custom application exception for standardized error handling.

    Attributes:
        error_code (int): Custom application-specific error code.
        error_message (str): Description of the error.
        error (Any, optional): Additional error details (e.g., stack trace, validation issues).
        status_code (int): HTTP status code associated with this error (default is 500).
    """

    def __init__(
        self,
        error_code: int,
        error_message: str,
        error: Union[Any, None] = None,
        status_code: int = 500,
    ):
        """
        Initialize an AppError instance.

        Args:
            error_code (int): A unique application-defined error code.
            error_message (str): A human-readable message describing the error.
            error (Any, optional): Additional context or data about the error.
            status_code (int, optional): HTTP status code to return (default is 500).
        """
        self.status_code = status_code
        self.error_code = error_code
        self.error_message = error_message
        self.error = error
        super().__init__(self.error_message)

    def __str__(self) -> str:
        """
        Return a string representation of the error message.

        Returns:
            str: A formatted string containing the error code and message.
        """
        return (
            f"AppError(status_code={self.status_code}, "
            f"error_code={self.error_code}, message='{self.error_message}', "
            f"error={self.error})"
        )

    def __repr__(self) -> str:
        """
        Return a string representation of the AppError instance.
        Returns:
            str: A string representation of the AppError instance.
        """
        return f"AppError(error_code={self.error_code}, error_message={self.error_message}, status_code={self.status_code}, error={self.error})"

    def to_dict(self) -> dict[str, Any]:
        """
        Return a dictionary representation of the AppError instance.

        Returns:
            dict: A dictionary containing the error code, message, and additional details.
        """
        return {
            "error_code": self.error_code,
            "error_message": self.error_message,
            "status_code": self.status_code,
            "error": self.error,
        }
