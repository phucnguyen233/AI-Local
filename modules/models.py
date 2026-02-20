from dotenv import load_dotenv
import os
import dotenv
from openai import AsyncOpenAI
from agents import set_default_openai_client
from agents import OpenAIResponsesModel, ModelSettings

load_dotenv()

CLIENT = AsyncOpenAI(base_url=os.getenv("BASE_URL_OLLAMA"), api_key="ollama")

MODELS = [
    "granite4:350m",
    "lfm2.5-thinking:1.2b",
    "qwen3:1.7b",
]

def get_model(model_name: str) -> OpenAIResponsesModel:
    return OpenAIResponsesModel(
        model=model_name,
        openai_client=CLIENT,
    )

def get_model_settings(
        max_tokens: int = 10000,
        temperature: float = 0,
        tool_choice: str = None,

) -> ModelSettings:
    return ModelSettings(
        max_tokens=max_tokens,
        temperature=temperature,
        tool_choice=tool_choice,
    )