import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "shared" / "scripts"
sys.path.insert(0, str(SHARED))


class VietnameseDocxIntegrationTests(unittest.TestCase):
    def test_skill_payload_is_self_contained(self):
        skill = ROOT / "skills" / "vietnamese-docx"
        for relative in (
            "SKILL.md",
            "LICENSE",
            "README.md",
            "scripts/cli.py",
            "scripts/validate_docx.py",
            "references/academic-report.md",
            "references/validation-checklist.md",
            "assets/schemas/document-input.schema.json",
        ):
            self.assertTrue((skill / relative).is_file(), relative)

    def test_docx_route_is_conservative(self):
        from route import route

        result = route(
            "Tạo báo cáo Word DOCX học thuật tiếng Việt cho CS116",
            course="CS116",
            has_sample=True,
        )
        self.assertEqual(result["kind"], "docx")
        self.assertEqual(result["specialist"], "vietnamese-docx")
        self.assertEqual(result["supporting_skills"], ["vietnamese-docx"])
        self.assertTrue(result["requires_agent_review"])
        self.assertFalse(result["routing_ambiguous"])

    def test_vietnamese_style_is_declared_for_scientific_reports(self):
        from route import route

        result = route("Báo cáo CS116 Kaggle song ngữ Việt Anh")
        self.assertEqual(result["specialist"], "uit-nckh")
        self.assertEqual(result["supporting_skills"], ["vietnamese-docx"])


if __name__ == "__main__":
    unittest.main()
