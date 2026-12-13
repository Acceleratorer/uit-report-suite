import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared/scripts"))
from build import classify_log
from install import install


class ToolsTests(unittest.TestCase):
    def test_log(self):
        fatal, warnings = classify_log("LaTeX Warning: Citation 'x' undefined.\n"
                                       "Missing character: There is no A!\n"
                                       "Overfull \\hbox (7.2pt too wide)\n"
                                       "Overfull \\hbox (1.2pt too wide)")
        self.assertEqual(len(fatal), 3)
        self.assertEqual(len(warnings), 1)

    def test_install_safe_and_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp) / ".agents"
            install(temp, dry_run=True)
            self.assertFalse(dest.exists())
            install(temp)
            install(temp)
            skill = dest / "skills/uit-report/SKILL.md"
            self.assertTrue(skill.is_file())
            self.assertTrue((dest / "shared/templates/registry.json").is_file())
            skill.write_text("local changes", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install(temp)
            self.assertEqual(skill.read_text(), "local changes")
