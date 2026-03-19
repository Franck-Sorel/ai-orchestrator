class MockProvider:
    def __init__(self, name: str) -> None:
        self.name = name

    def generate(self, prompt: str) -> str:
        return f"[{self.name}] {prompt}"
