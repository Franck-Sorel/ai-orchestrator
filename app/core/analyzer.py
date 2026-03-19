def classify(prompt: str) -> str:
    prompt_lower = prompt.lower()

    if any(word in prompt_lower for word in ["latest", "news", "today", "recent"]):
        return "search_required"

    if any(word in prompt_lower for word in ["code", "function", "bug", "error"]):
        return "code"

    if len(prompt) > 200:
        return "complex_reasoning"

    return "simple_qa"
