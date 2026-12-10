from urllib.parse import quote

from src.config import SETTINGS


def managed_agent_url() -> str | None:
    agent_id = SETTINGS.beyond_agent_id.strip()
    if not agent_id:
        return None
    return f"https://bey.chat/{quote(agent_id, safe='')}"


def avatar_status() -> dict:
    if not managed_agent_url():
        return {
            "available": False,
            "message": "Set BEYOND_PRESENCE_AGENT_ID to embed your Beyond Presence Managed Agent.",
        }
    return {
        "available": True,
        "message": (
            "The Managed Agent is ready to embed. Conversation transcripts and insights "
            "remain in Beyond Presence Studio; this Free-plan embed does not populate "
            "the scorecard in this app."
        ),
    }

