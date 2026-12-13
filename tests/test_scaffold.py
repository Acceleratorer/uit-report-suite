import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared/scripts"))
from scaffold import scaffold

class SuiteTests(unittest.TestCase):
    def test_profiles(self):
        profiles = json.loads((ROOT / "shared/templates/registry.json").read_text())["profiles"]
        with tempfile.TemporaryDirectory() as temp:
            for profile in profiles:
                dest = Path(temp) / profile
                scaffold(profile, dest)
                for name in ("main.tex", "metadata.tex", "sections/body.tex", "HANDOFF.md"):
                    self.assertTrue((dest / name).is_file())
                with self.assertRaises(FileExistsError):
                    scaffold(profile, dest)

    def test_skills(self):
        for name in ("uit-report", "uit-lab-report", "uit-do-an", "uit-tieu-luan", "uit-nckh", "uit-report-qa"):
            content = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(content.startswith("---\nname: " + name + "\n"))
            self.assertIn("description:", content)

if __name__ == "__main__":
    unittest.main()
