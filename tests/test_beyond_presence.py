from types import SimpleNamespace

import src.beyond_presence as beyond_presence


def test_managed_agent_url_uses_configured_agent_id(monkeypatch):
    monkeypatch.setattr(
        beyond_presence,
        "SETTINGS",
        SimpleNamespace(beyond_agent_id="agent-id_123"),
    )

    assert beyond_presence.managed_agent_url() == "https://bey.chat/agent-id_123"
    assert beyond_presence.avatar_status()["available"] is True


def test_managed_agent_url_is_unavailable_without_agent_id(monkeypatch):
    monkeypatch.setattr(
        beyond_presence,
        "SETTINGS",
        SimpleNamespace(beyond_agent_id=" "),
    )

    assert beyond_presence.managed_agent_url() is None
    assert beyond_presence.avatar_status()["available"] is False
