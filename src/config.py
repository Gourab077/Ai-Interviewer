import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    groq_model: str = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    beyond_api_key: str = os.getenv("BEYOND_PRESENCE_API_KEY", "")
    beyond_agent_id: str = os.getenv("BEYOND_PRESENCE_AGENT_ID", "")
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "5"))
    max_resume_chars: int = int(os.getenv("MAX_RESUME_CHARS", "12000"))
    interview_question_count: int = int(os.getenv("INTERVIEW_QUESTION_COUNT", "6"))
    llm_timeout_seconds: int = int(os.getenv("LLM_TIMEOUT_SECONDS", "30"))


SETTINGS = Settings()

