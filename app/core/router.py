from app.models.task import ExecuteResponse
from app.providers.mock_provider import MockProvider

PROMPT_LENGTH_THRESHOLD = 100


cheap_provider = MockProvider(name="cheap_model")
strong_provider = MockProvider(name="strong_model")


def route_prompt(prompt: str) -> ExecuteResponse:
    provider = cheap_provider if len(prompt) < PROMPT_LENGTH_THRESHOLD else strong_provider
    answer = provider.generate(prompt)
    return ExecuteResponse(
        provider=provider.name,
        response=answer,
    )
