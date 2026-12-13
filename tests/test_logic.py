import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from logic import (  # noqa: E402
    accuracy_percent,
    diagnostic_questions,
    is_correct,
    questions_for_zone,
    recommend_zone,
    validate_question_bank,
)
from question_bank import TWM_ACTIVITIES, QUESTIONS  # noqa: E402


class IndicesExplorerTests(unittest.TestCase):
    def test_question_bank_is_valid(self):
        self.assertTrue(validate_question_bank())

    def test_all_eight_twm_components_exist_once(self):
        self.assertEqual(len(TWM_ACTIVITIES), 8)
        self.assertEqual({x["id"] for x in TWM_ACTIVITIES}, {f"TWM.0{i}" for i in range(1, 9)})

    def test_three_zones_have_questions(self):
        for zone in ("explorer", "investigator", "mastermind"):
            self.assertGreaterEqual(len(questions_for_zone(zone)), 5)

    def test_diagnostic_has_six_questions_across_three_zones(self):
        questions = diagnostic_questions()
        self.assertEqual(len(questions), 6)
        self.assertEqual({q["zone"] for q in questions}, {"explorer", "investigator", "mastermind"})

    def test_answer_checking(self):
        q = diagnostic_questions()[0]
        self.assertTrue(is_correct(q, q["answer"]))
        self.assertFalse(is_correct(q, (q["answer"] + 1) % 4))

    def test_diagnostic_recommendations(self):
        self.assertEqual(recommend_zone(0, 6), "explorer")
        self.assertEqual(recommend_zone(3, 6), "investigator")
        self.assertEqual(recommend_zone(5, 6), "mastermind")
        self.assertEqual(recommend_zone(6, 6), "mastermind")

    def test_accuracy(self):
        self.assertEqual(accuracy_percent(3, 4), 75)
        self.assertEqual(accuracy_percent(0, 0), 0)

    def test_key_mathematical_answers(self):
        by_id = {q["id"]: q for q in QUESTIONS}
        expected = {
            "EX3": "16",
            "EX7": "5<sup>3</sup>",
            "IN1": "4<sup>5</sup>",
            "IN2": "7<sup>3</sup>",
            "IN3": "3<sup>8</sup>",
            "IN4": "1",
            "IN5": "1/8",
            "IN6": "5",
            "MA5": "x = −3",
            "MA6": "64",
            "MA9": "2<sup>6</sup> = 64 cm<sup>2</sup>",
            "LAB07": "Incorrect. The same-base index law applies to multiplication, not addition; 9 + 27 = 36.",
        }
        for question_id, expected_text in expected.items():
            question = by_id[question_id]
            self.assertIn(expected_text, question["options"][question["answer"]]["en"], question_id)


if __name__ == "__main__":
    unittest.main()
