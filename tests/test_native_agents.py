import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
try:
    import tomllib
except ImportError:
    tomllib = None

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from install_agents import install_agents, MANIFEST, SOURCE


class NativeAgentTests(unittest.TestCase):
    @unittest.skipIf(tomllib is None, "TOML schema check needs Python 3.11+")
    def test_schema(self):
        files=sorted(SOURCE.glob("*.toml"))
        self.assertEqual(len(files),6)
        for file in files:
            with file.open("rb") as stream:
                role=tomllib.load(stream)
            self.assertEqual(role["name"],file.stem)
            self.assertTrue(role["description"])
            self.assertTrue(role["developer_instructions"])
            self.assertNotIn("model",role)
            self.assertNotIn("mcp_servers",role)
        for name in ("uit-repo-auditor","uit-literature-verifier","uit-independent-reviewer"):
            with (SOURCE/f"{name}.toml").open("rb") as stream:
                self.assertEqual(tomllib.load(stream)["sandbox_mode"],"read-only")

    def test_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/".codex").mkdir()
            cfg=root/".codex/config.toml"
            cfg.write_text("# custom config",encoding="utf-8")
            dest=install_agents(root,dry_run=True)
            self.assertFalse(dest.exists())
            install_agents(root)
            install_agents(root)
            self.assertEqual(len(json.loads((dest/MANIFEST).read_text())["files"]),6)
            local=dest/"uit-repo-auditor.toml"
            local.write_text("my edits",encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install_agents(root,upgrade=True)
            self.assertEqual(local.read_text(),"my edits")
            self.assertEqual(cfg.read_text(),"# custom config")

    def test_upgrade(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            src=root/"source"
            src.mkdir()
            file=src/"uit-example.toml"
            file.write_text("v1",encoding="utf-8")
            with patch("install_agents.SOURCE",src):
                dest=install_agents(root/"project")
                file.write_text("v2",encoding="utf-8")
                with self.assertRaises(FileExistsError):
                    install_agents(root/"project")
                install_agents(root/"project",upgrade=True,dry_run=True)
                self.assertEqual((dest/file.name).read_text(),"v1")
                install_agents(root/"project",upgrade=True)
                self.assertEqual((dest/file.name).read_text(),"v2")
