import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared/scripts"))
from route import route


class RouteTests(unittest.TestCase):
    def test_course_is_not_kind(self):
        self.assertIsNone(route("Báo cáo CS116.R12")["specialist"])
        self.assertEqual(route("Lab 8 CS116.R12")["specialist"], "uit-lab-report")
        self.assertEqual(route("Đồ án Kaggle CS116")["specialist"], "uit-nckh")
        self.assertEqual(route("Đồ án triển khai NT536")["specialist"], "uit-do-an")

    def test_sample_priority(self):
        result = route("Đồ án Kaggle CS116", has_sample=True)
        self.assertEqual(result["profile"], "scientific-article")
        self.assertEqual(result["layout_action"], "inspect-supplied-sample")
        self.assertTrue(result["requires_agent_review"])

    def test_ambiguity_and_unknown_course(self):
        self.assertTrue(route("Lab Kaggle CS116")["routing_ambiguous"])
        self.assertIsNone(route("Lab Kaggle CS116")["specialist"])
        result = route("Lab Kaggle CS116", kind="research")
        self.assertEqual(result["specialist"], "uit-nckh")
        self.assertTrue(route("Lab IT005 và IT010")["routing_ambiguous"])
        self.assertFalse(route("Lab ZZ999")["course_registered"])
        self.assertEqual(route("Kiểm tra PDF",has_sample=True)["layout_action"],"preserve-existing")
        self.assertEqual(route("Báo cáo",kind="survey",course="CS116")["course"],"CS116")
