from src.config import SETTINGS


def avatar_status() -> dict:
    if not SETTINGS.beyond_api_key or not SETTINGS.beyond_agent_id:
        return {
            "available": False,
            "message": "Avatar mode is not configured. Confirm Beyond Presence account access and set the API credentials.",
        }
    return {
        "available": False,
        "message": "Beyond Presence credentials are present, but this prototype requires confirmation of the provider SDK and response-capture workflow.",
    }

