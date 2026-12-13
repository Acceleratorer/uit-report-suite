import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from demo import create_demo
from demo_experiments import EXPERIMENTS
from install import install, MANIFEST


class CommunityTests(unittest.TestCase):
    def test_demos(self):
        with tempfile.TemporaryDirectory() as tmp:
            for profile,run in EXPERIMENTS.items():
                dest=Path(tmp)/profile
                self.assertTrue(create_demo(profile,dest).exists())
                result=json.loads((dest/"evidence/results.json").read_text(encoding="utf-8"))
                self.assertEqual(result,json.loads(json.dumps(run())))
                self.assertTrue(all(result["checks"].values()))
                self.assertNotIn("TODO",(dest/"sections/body.tex").read_text(encoding="utf-8"))
                with self.assertRaises(FileExistsError):
                    create_demo(profile,dest)

    def test_upgrade(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            source=root/"source"
            (source/"skills/example").mkdir(parents=True)
            file=source/"skills/example/SKILL.md"
            file.write_text("v1",encoding="utf-8")
            dest=root/"project"
            with patch("install.ROOT",source):
                target=install(dest)
                installed=target/"skills/example/SKILL.md"
                self.assertTrue((target/MANIFEST).exists())
                file.write_text("v2",encoding="utf-8")
                with self.assertRaises(FileExistsError):
                    install(dest)
                install(dest,dry_run=True,upgrade=True)
                self.assertEqual(installed.read_text(),"v1")
                install(dest,upgrade=True)
                self.assertEqual(installed.read_text(),"v2")
                installed.write_text("local edits",encoding="utf-8")
                file.write_text("v3",encoding="utf-8")
                with self.assertRaises(FileExistsError):
                    install(dest,upgrade=True)
                self.assertEqual(installed.read_text(),"local edits")
