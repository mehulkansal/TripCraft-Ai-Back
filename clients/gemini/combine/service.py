from google.genai import types
from pydantic import BaseModel
from clients.gemini.base import GeminiModelBaseService
from clients.gemini.combine.schema import (
    TravelAssistantModelOutput,
    TravelAssistantUserInput,
)


class TravelAssistantService(GeminiModelBaseService):
    """
    TravelAssistantService for generating structured travel booking responses
    (hotel/flight) along with conversational reply.
    """

    model_name = "gemini-2.0-flash"
    temperature = 0.5
    max_output_tokens = 800
    system_instruction_prompt = "combine"

    input_schema = TravelAssistantUserInput
    output_schema = TravelAssistantModelOutput

    @staticmethod
    def _build_response_schema() -> types.Schema:
        """Gemini schema for TravelAssistantModelOutput."""

        metadata_schema = types.Schema(
            type=types.Type.OBJECT,
            properties={
                # Hotel
                "city": types.Schema(type=types.Type.STRING),
                "amenities": types.Schema(type=types.Type.STRING),
                "hotelRating": types.Schema(type=types.Type.STRING),
                "numberOfAdultsPerRoom": types.Schema(type=types.Type.STRING),
                "checkInDate": types.Schema(type=types.Type.STRING),
                "checkOutDate": types.Schema(type=types.Type.STRING),
                "countryOfResidence": types.Schema(type=types.Type.STRING),
                "roomQuantity": types.Schema(type=types.Type.STRING),
                "priceRange": types.Schema(type=types.Type.STRING),
                "currency": types.Schema(type=types.Type.STRING),
                "boardType": types.Schema(type=types.Type.STRING),
                "bestRateOnly": types.Schema(type=types.Type.STRING),
                # Flight
                "originCity": types.Schema(type=types.Type.STRING),
                "destinationCity": types.Schema(type=types.Type.STRING),
                "departureDate": types.Schema(type=types.Type.STRING),
                "returnDate": types.Schema(type=types.Type.STRING),
                "adults": types.Schema(type=types.Type.STRING),
                "children": types.Schema(type=types.Type.STRING),
                "infants": types.Schema(type=types.Type.STRING),
                "travelClass": types.Schema(type=types.Type.STRING),
                "nonStop": types.Schema(type=types.Type.STRING),
                "maxPrice": types.Schema(type=types.Type.STRING),
            },
        )

        return types.Schema(
            type=types.Type.OBJECT,
            required=["llmResponse"],
            properties={
                "llmResponse": types.Schema(type=types.Type.STRING),
                "metadata": metadata_schema,
                "completedCollection": types.Schema(type=types.Type.BOOLEAN),
            },
        )

    def generate(self, user_input: TravelAssistantUserInput) -> BaseModel:
        """
        Generate a structured travel assistant response with previous metadata context.
        """
        # Include both query and previous metadata in the content
        parts = [
            types.Part.from_text(text=f"User query: {user_input.query}"),
        ]

        if user_input.previous_metadata:
            parts.append(
                types.Part.from_text(
                    text=f"Previous metadata: {user_input.previous_metadata.json(by_alias=True)}"
                )
            )

        contents = [types.Content(role="user", parts=parts)]

        response_schema = self._build_response_schema()
        config = self._generate_content_config(response_schema=response_schema)

        return self._stream_response(contents=contents, config=config)
