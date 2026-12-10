from types import SimpleNamespace

from src.groq_service import GroqService


class FakeCompletions:
    def __init__(self):
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        if len(self.calls) == 1:
            raise RuntimeError(
                "Error code: 400 - json_validate_failed: Failed to validate JSON"
            )
        return SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content='```json\n{"summary":"ready"}\n```')
                )
            ]
        )


def test_json_validation_failure_retries_without_json_mode():
    completions = FakeCompletions()
    service = GroqService.__new__(GroqService)
    service.client = SimpleNamespace(
        chat=SimpleNamespace(completions=completions)
    )

    assert service._json("resume prompt", "resume assistant") == {"summary": "ready"}
    assert len(completions.calls) == 2
    assert completions.calls[0]["response_format"] == {"type": "json_object"}
    assert "response_format" not in completions.calls[1]
    assert "valid JSON object" in completions.calls[1]["messages"][0]["content"]
