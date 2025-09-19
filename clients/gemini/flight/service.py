from google.genai import types
from pydantic import BaseModel

from clients.gemini.base import GeminiModelBaseService
from clients.gemini.flight.schema import FlightAssistantUserInput, FlightAssistantModelOutput


class FlightAssistantService(GeminiModelBaseService):
    """
    FlightAssistantService implementation for generating structured
    flight booking responses along with conversational reply.
    """

    model_name = "gemini-2.5-pro"
    temperature = 0.5
    max_output_tokens = 512
    system_instruction_prompt = "flight"

    input_schema = FlightAssistantUserInput
    output_schema = FlightAssistantModelOutput

    @staticmethod
    def _build_response_schema() -> types.Schema:
        """
        Builds a Gemini Schema for the FlightAssistantModelOutput
        based on the properties of the Pydantic model.
        """

        # Schema for metadata (flight booking fields)
        metadata_schema = types.Schema(
            type=types.Type.OBJECT,
            properties={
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

        # Main response schema
        return types.Schema(
            type=types.Type.OBJECT,
            required=["llmResponse"],
            properties={
                "llmResponse": types.Schema(type=types.Type.STRING),
                "metadata": metadata_schema,
                "completedCollection": types.Schema(type=types.Type.BOOLEAN),
            },
        )

    def generate(self, user_input: BaseModel) -> BaseModel:
        """
        Generate a structured flight assistant response based on user input.
        """
        contents = self._build_content(user_input)

        # Build schema for response
        response_schema = self._build_response_schema()
        config = self._generate_content_config(response_schema=response_schema)

        # Get streamed response
        return self._stream_response(contents=contents, config=config)
