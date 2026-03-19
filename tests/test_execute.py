from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_execute_uses_cheap_model_for_short_prompts() -> None:
    response = client.post("/execute", json={"prompt": "Explain Kubernetes simply"})

    assert response.status_code == 200
    assert response.json() == {
        "provider": "cheap_model",
        "response": "[cheap_model] Explain Kubernetes simply",
    }


def test_execute_uses_strong_model_for_long_prompts() -> None:
    prompt = "Explain Kubernetes simply. " * 8
    response = client.post("/execute", json={"prompt": prompt})

    assert response.status_code == 200
    assert response.json() == {
        "provider": "strong_model",
        "response": f"[strong_model] {prompt}",
    }
