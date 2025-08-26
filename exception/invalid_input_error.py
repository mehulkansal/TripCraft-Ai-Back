from typing import Any, Union

from exception.app_exception import AppError


class InvalidInputError(AppError):
    def __init__(
        self,
        error_code: int,
        error_message: str = "Invalid input provided.",
        error: Union[Any, None] = None,
        status_code: int = 422,
    ):
        super().__init__(
            error_code=error_code,
            error_message=error_message,
            error=error,
            status_code=status_code,
        )
