PROVIDERS = {
    "cheap_model": {
        "quality": 0.6,
        "cost": 0.1,
        "latency": 0.2,
    },
    "strong_model": {
        "quality": 0.95,
        "cost": 0.8,
        "latency": 0.6,
    },
}

WEIGHTS = {
    "quality": 0.5,
    "cost": 0.3,
    "latency": 0.2,
}


def score(provider: dict[str, float], weights: dict[str, float] = WEIGHTS) -> float:
    return (
        weights["quality"] * provider["quality"]
        - weights["cost"] * provider["cost"]
        - weights["latency"] * provider["latency"]
    )


def choose_provider(task_type: str) -> str:
    if task_type == "complex_reasoning":
        weights = {"quality": 0.7, "cost": 0.2, "latency": 0.1}
    else:
        weights = WEIGHTS

    best = None
    best_score = float("-inf")

    for name, provider in PROVIDERS.items():
        provider_score = score(provider, weights)
        if provider_score > best_score:
            best = name
            best_score = provider_score

    return best or "cheap_model"
