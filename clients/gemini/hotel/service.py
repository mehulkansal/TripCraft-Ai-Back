from google.genai import types
from pydantic import BaseModel

from clients.gemini.base import GeminiModelBaseService
from clients.gemini.hotel.schema import HotelAssistantModelOutput, HotelAssistantUserInput


class HotelAssistantService(GeminiModelBaseService):
    """
    HotelAssistantService implementation for generating structured
    hotel booking responses along with conversational reply.
    """

    model_name = "gemini-2.5-pro"
    temperature = 0.5
    max_output_tokens = 512
    system_instruction_prompt = "hotel"

    input_schema = HotelAssistantUserInput
    output_schema = HotelAssistantModelOutput

    @staticmethod
    def _build_response_schema() -> types.Schema:
        """
        Builds a Gemini Schema for the HotelAssistantModelOutput
        based on the properties of the Pydantic model.
        """

        metadata_schema = types.Schema(
            type=types.Type.OBJECT,
            properties={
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

    def generate(self, user_input: BaseModel) -> BaseModel:
        """
        Generate a structured hotel assistant response based on user input.
        """
        contents = self._build_content(user_input)

        # Build schema for response
        response_schema = self._build_response_schema()
        config = self._generate_content_config(response_schema=response_schema)

        # Get streamed response
        return self._stream_response(contents=contents, config=config)
