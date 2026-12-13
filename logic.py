"""Pure Python helpers shared by the browser app and local unit tests."""

from question_bank import QUESTIONS, DIAGNOSTIC_IDS, ZONE_META

ZONE_ORDER = ("explorer", "investigator", "mastermind")


def question_by_id(question_id):
    for question in QUESTIONS:
        if question["id"] == question_id:
            return question
    raise KeyError(f"Unknown question id: {question_id}")


def questions_for_zone(zone):
    if zone not in ZONE_ORDER:
        raise ValueError(f"Unknown zone: {zone}")
    return [q for q in QUESTIONS if q["zone"] == zone and not q["id"].startswith("LAB")]


def diagnostic_questions():
    return [question_by_id(question_id) for question_id in DIAGNOSTIC_IDS]


def is_correct(question, selected_index):
    return selected_index == question["answer"]


def recommend_zone(correct, total=6):
    """Recommend a starting zone from a short diagnostic, not a formal PL grade."""
    if total <= 0:
        return "explorer"
    ratio = correct / total
    if ratio < 0.5:
        return "explorer"
    if ratio < (5 / 6):
        return "investigator"
    return "mastermind"


def accuracy_percent(correct, attempted):
    return round((correct / attempted) * 100) if attempted else 0


def validate_question_bank():
    ids = [q["id"] for q in QUESTIONS]
    assert len(ids) == len(set(ids)), "Question IDs must be unique"
    for q in QUESTIONS:
        assert q["zone"] in ZONE_ORDER, q["id"]
        assert 0 <= q["answer"] < len(q["options"]), q["id"]
        assert len(q["options"]) == 4, q["id"]
        for language in ("en", "ms"):
            assert q["prompt"].get(language), (q["id"], language)
            assert q["hint"].get(language), (q["id"], language)
            assert q["explanation"].get(language), (q["id"], language)
            assert all(option.get(language) for option in q["options"]), (q["id"], language)
    assert all(question_id in ids for question_id in DIAGNOSTIC_IDS)
    return True
