from src.groq_service import GroqService


WEIGHTS = {
    "relevance": 30,
    "role_knowledge": 25,
    "clarity": 20,
    "examples": 15,
    "problem_solving": 10,
}


def overall_score(dimension_scores: dict[str, int], unassessed: list[str]) -> int:
    assessed_weight = sum(weight for name, weight in WEIGHTS.items() if name not in unassessed)
    if assessed_weight == 0:
        return 0
    weighted = sum(
        dimension_scores[name] * WEIGHTS[name]
        for name in WEIGHTS
        if name not in unassessed
    )
    return round(weighted / assessed_weight)


def fallback_analysis(resume_text: str, target_role: str) -> dict:
    words = [word.strip(".,;:/()[]{}") for word in resume_text.split()]
    likely_skills = sorted({
        word for word in words
        if len(word) >= 3 and word.lower() in {
            "python", "java", "javascript", "typescript", "sql", "react", "django",
            "flask", "streamlit", "aws", "azure", "docker", "git", "html", "css",
            "machine", "learning", "data", "analysis", "api", "apis",
        }
    }, key=str.lower)
    return {
        "summary": f"Resume context prepared for a {target_role} interview.",
        "skills": likely_skills,
        "experience": ["Review the submitted resume for specific work experience."],
        "education": ["Review the submitted resume for education details."],
        "projects": ["Review the submitted resume for project examples."],
        "topics_to_explore": likely_skills[:5] or ["role fundamentals", "project experience"],
        "unclear_or_missing": ["Groq was unavailable, so analysis may be limited."],
    }


def fallback_question(target_role: str, summary: dict, sequence: int) -> str:
    topics = summary.get("topics_to_explore", [])
    topic = topics[(sequence - 1) % len(topics)] if topics else "your experience"
    templates = [
        f"Why are you interested in the {target_role} role?",
        f"How would your resume prepare you for this {target_role} position?",
        f"Tell me about a project involving {topic} and what you contributed.",
        f"What is a challenging problem you solved, and how did you approach it?",
        f"How do you work effectively when requirements are unclear?",
        f"What strength would you bring to a {target_role} team?",
    ]
    return templates[(sequence - 1) % len(templates)]


def fallback_evaluation(turns: list) -> dict:
    answers = [turn.answer for turn in turns]
    lengths = [len(answer.split()) for answer in answers]
    average = sum(lengths) / max(len(lengths), 1)
    score = 45 if average < 15 else 65 if average < 40 else 75
    dimensions = {
        "relevance": score,
        "role_knowledge": score,
        "clarity": score,
        "examples": 50 if average < 25 else score,
        "problem_solving": 50 if average < 25 else score,
    }
    return {
        "dimension_scores": dimensions,
        "unassessed": [] if answers else ["relevance", "role_knowledge", "clarity", "examples", "problem_solving"],
        "strengths": ["You completed the practice session."],
        "improvements": ["Use a structured answer, include specific examples, and explain your reasoning."],
        "feedback_summary": "This is local fallback feedback because Groq was unavailable.",
    }

