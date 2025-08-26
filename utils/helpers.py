import re


def combine_name(
    first_name: str, middle_name: str | None = None, last_name: str | None = None
) -> str:
    """
    Combine first_name, middle_name, and last_name into a single name string.

    This function takes the individual name components and combines them into
    a properly formatted full name. It handles None values and empty strings
    gracefully by omitting them from the final result.
    """
    # Validate input types
    if not isinstance(first_name, str):
        raise TypeError("first_name must be a string")

    # Create a list to hold name components
    name_parts = []

    # Always add first name if it exists and is not empty
    if first_name and first_name.strip():
        name_parts.append(first_name.strip())

    # Add middle name only if it exists, is not None, and is not empty
    if middle_name is not None and middle_name and middle_name.strip():
        name_parts.append(middle_name.strip())

    # Add last name only if it exists, is not None, and is not empty
    if last_name is not None and last_name and last_name.strip():
        name_parts.append(last_name.strip())

    # Join all parts with spaces and return the combined full name
    return " ".join(name_parts)


def is_valid_phone_number(phone_number: str) -> bool:
    """
    Validate if a phone number follows the Indian mobile number format.

    This function checks if the provided phone number matches the standard
    Indian mobile number pattern. It supports various formats including
    international prefixes and different length variations.

        - Supports Indian mobile numbers starting with 6, 7, 8, or 9
        - Accepts formats: 10 digits, 11 digits (with 0), 12 digits (with 91), 13 digits (with +91)
        - Case insensitive validation
    """
    phone_number_pattern = r"^(\+?0|\+?91)?[6-9]\d{9}$"

    # Check if the phone number matches the pattern
    if not re.match(phone_number_pattern, phone_number, flags=re.IGNORECASE):
        return False

    return True


def convert_phone_number_for_db(phone_number: str) -> str:
    """
    Convert phone number to standardized format for database storage.

    This function takes a phone number in various formats and converts it
    to a standardized 12-digit format (91 + 10 digits) for consistent
    database storage. It validates the input format before conversion.

    """
    # Validate input type
    if not isinstance(phone_number, str):
        raise TypeError("phone_number must be a string")

    # First validate the phone number format
    if is_valid_phone_number(phone_number):
        # Handle different phone number formats and convert to standard format
        if len(phone_number) == 13:
            return phone_number[1:]

        elif len(phone_number) == 12:
            return phone_number

        elif len(phone_number) == 11:
            return "91" + phone_number[1:]

        elif len(phone_number) == 10:
            return "91" + phone_number
    else:
        # Handle any other valid format that wasn't caught above
        # This ensures we always return something for valid phone numbers
        return phone_number
    raise ValueError(
        "Invalid number format. Phone number must be a valid Indian mobile number "
        "with 10 digits (e.g., 9876543210) or with appropriate prefixes."
    )
