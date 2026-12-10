import src.auth_ui as auth_ui
from src.models import InterviewSession


def test_demo_session_starts_in_interview_chat(monkeypatch):
    session_state = {
        "session": InterviewSession(candidate_name="Old candidate"),
        "answer_old": "previous answer",
    }
    monkeypatch.setattr(auth_ui.st, "session_state", session_state)

    auth_ui.start_demo_session()

    demo_session = session_state["session"]
    assert demo_session.status == "interview"
    assert demo_session.candidate_name == "Demo Candidate"
    assert demo_session.target_role == "Software Engineer"
    assert demo_session.resume_summary["summary"].startswith("Synthetic demo profile")
    assert session_state["auth_user"]["is_demo"] is True
    assert session_state["_auth_redirect_to_dashboard"] is True
    assert "answer_old" not in session_state
