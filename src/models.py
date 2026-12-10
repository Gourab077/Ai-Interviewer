from dataclasses import dataclass, field
from datetime import datetime
from typing import Any
import uuid


@dataclass
class InterviewTurn:
    turn_id: str
    question: str
    answer: str = ""
    sequence_number: int = 1


@dataclass
class InterviewSession:
    session_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    candidate_name: str = ""
    target_role: str = ""
    resume_text: str = ""
    resume_summary: dict[str, Any] = field(default_factory=dict)
    interview_mode: str = "text"
    status: str = "candidate_details"
    created_at: datetime = field(default_factory=datetime.utcnow)
    completed_at: datetime | None = None
    turns: list[InterviewTurn] = field(default_factory=list)


@dataclass
class InterviewResult:
    overall_score: int
    dimension_scores: dict[str, int]
    unassessed: list[str]
    strengths: list[str]
    improvements: list[str]
    feedback_summary: str

