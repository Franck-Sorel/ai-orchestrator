from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_execute_uses_cheap_model_for_short_prompts() -> None:
    response = client.post("/execute", json={"prompt": "Explain Docker"})

    assert response.status_code == 200
    assert response.json() == {
        "task_type": "simple_qa",
        "provider": "cheap_model",
        "response": "[cheap_model] Explain Docker",
    }


def test_execute_uses_strong_model_for_complex_reasoning() -> None:
    prompt = (
        "Explain how distributed consensus works in detail with examples. "
        "Compare Paxos, Raft, and Byzantine fault tolerant approaches, explain "
        "leader election, quorum rules, failure handling, split-brain risks, and "
        "walk through a concrete scenario showing how nodes recover after network partitions."
    )
    response = client.post("/execute", json={"prompt": prompt})

    assert response.status_code == 200
    assert response.json() == {
        "task_type": "complex_reasoning",
        "provider": "strong_model",
        "response": f"[strong_model] {prompt}",
    }


def test_execute_classifies_search_required() -> None:
    prompt = "What are the latest AI news today?"
    response = client.post("/execute", json={"prompt": prompt})

    assert response.status_code == 200
    assert response.json() == {
        "task_type": "search_required",
        "provider": "cheap_model",
        "response": (
            f"[cheap_model] {prompt}\n\n"
            f"Context:\n[SEARCH RESULTS for '{prompt}']"
        ),
    }
