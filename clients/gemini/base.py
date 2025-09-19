import json
import logging
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Type

from google import genai
from google.genai import types
from pydantic import BaseModel

from config.client import ConfigClient


class GeminiModelBaseService(ABC):
    """
    Abstract base class for Gemini model service implementations.
    Provides a singleton GenAI client, prompt loading, and helpers
    for building and streaming model responses.

    Subclasses must define:
    - model_name
    - temperature
    - max_output_tokens
    - input_schema
    - output_schema
    - generate method logic
    """

    def __init__(self):
        self._client = genai.Client(
            api_key=ConfigClient.get_property(section="GEMINI", key="API_KEY"),
        )
        self.logger = logging.getLogger("GeminiModelBaseService")

    @property
    @abstractmethod
    def model_name(self) -> str:
        """
        The name of the Gemini model to use.
        Must be implemented by subclasses.
        """
        pass

    @property
    @abstractmethod
    def temperature(self) -> float:
        """
        The temperature to use for generation.
        Controls randomness in model output.
        """
        pass

    @property
    @abstractmethod
    def max_output_tokens(self) -> int:
        """
        Maximum number of tokens allowed in the model's response.
        """
        pass

    @property
    @abstractmethod
    def system_instruction_prompt(self) -> str:
        """
        Name of the markdown prompt file (without `.md`) used for system instruction.
        Must be implemented by subclasses.
        """
        pass

    @property
    def system_instruction(self) -> str:
        """
        Loads the system instruction content from the prompts' folder.
        """
        return self.load_prompt(self.system_instruction_prompt)

    @property
    @abstractmethod
    def input_schema(self) -> Type[BaseModel]:
        """
        Pydantic model defining the structure of the input request.
        """
        pass

    @property
    @abstractmethod
    def output_schema(self) -> Type[BaseModel]:
        """
        Pydantic model defining the structure of the model's response
        """
        pass

    @staticmethod
    def load_prompt(prompt_name: str) -> str:
        """
        Loads the prompt file from the 'prompts' directory.
        """
        base_path = Path(__file__).resolve().parent / "prompts"
        prompt_path = base_path / f"{prompt_name}.md"
        if not prompt_path.exists():
            raise FileNotFoundError(f"Prompt file '{prompt_path}' does not exist.")
        return prompt_path.read_text(encoding="utf-8")

    @staticmethod
    def _build_content(user_input: BaseModel) -> list[types.Content]:
        """
        Converts user input into model-compatible content.
        """
        return [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=user_input.model_dump_json()),
                ],
            ),
        ]

    def _generate_content_config(
        self, response_schema: genai.types.Schema, response_type: str = "application/json"
    ) -> types.GenerateContentConfig:
        """
        Returns a default generation config, including system instruction.
        """
        return types.GenerateContentConfig(
            temperature=self.temperature,
            max_output_tokens=self.max_output_tokens,
            response_mime_type=response_type,
            response_schema=response_schema,
            system_instruction=[
                types.Part.from_text(text=self.system_instruction),
            ],
        )

    def _stream_response(
        self, contents: list[types.Content], config: types.GenerateContentConfig
    ) -> BaseModel:
        """
        Streams and returns the concatenated model response.
        """
        try:
            response_text = "".join(
                chunk.text
                for chunk in self._client.models.generate_content_stream(
                    model=self.model_name,
                    contents=contents,
                    config=config,
                )
            )

            self.logger.info("Raw model response text from Gemini model '%s'.", response_text)

            data = json.loads(response_text)
            return self.output_schema(**data)
        except json.JSONDecodeError as e:
            self.logger.error("JSON decoding failed: %s", e)
            raise ValueError(f"Failed to decode JSON from response: {e}") from e
        except TypeError as e:
            self.logger.error("Output model parsing failed: %s", e)
            raise TypeError(f"Failed to parse response into output model: {e}") from e

    @staticmethod
    def _built_response_schema() -> types.Schema:
        """
        Abstract method that must be implemented by subclasses to define the
        response schema for the model's output.

        Returns:
            types.Schema: The schema representing the structure of the model's response.
        """
        pass

    @abstractmethod
    def generate(self, user_input: BaseModel) -> BaseModel:
        """
        Abstract method that must be implemented by subclasses to handle
        input processing and model response handling.
        """
        raise NotImplementedError()
