from app.core.analyzer import classify
from app.core.decision_engine import choose_provider
from app.models.task import ExecuteResponse
from app.providers.mock_provider import MockProvider
from app.tools.search import search_web

providers = {
    "cheap_model": MockProvider(name="cheap_model"),
    "strong_model": MockProvider(name="strong_model"),
}


def route_prompt(prompt: str) -> ExecuteResponse:
    task_type = classify(prompt)
    provider_prompt = prompt

    if task_type == "search_required":
        search_results = search_web(prompt)
        provider_prompt = f"{prompt}\n\nContext:\n{search_results}"

    provider_name = choose_provider(task_type)
    provider = providers[provider_name]
    answer = provider.generate(provider_prompt)

    return ExecuteResponse(
        task_type=task_type,
        provider=provider.name,
        response=answer,
    )
