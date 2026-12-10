from src.interview_service import overall_score


WEIGHTS = ("relevance", "role_knowledge", "clarity", "examples", "problem_solving")


def test_weighted_score():
    scores = {name: 80 for name in WEIGHTS}
    assert overall_score(scores, []) == 80


def test_unassessed_adjusts_weight():
    scores = {name: 100 for name in WEIGHTS}
    assert overall_score(scores, ["examples", "problem_solving"]) == 100


def test_zero_assessed_score():
    scores = {name: 100 for name in WEIGHTS}
    assert overall_score(scores, list(WEIGHTS)) == 0
