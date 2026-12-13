import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared/scripts"))
from student_config import metadata, layout, tex_escape
from uit_report import new_report
from inspect_template import inspect_template


class StudentTests(unittest.TestCase):
    def test_metadata_and_overrides(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            meta = root / "student.json"
            meta.write_text(json.dumps({"title": r"AI & ML_100% \input{bad}"}), encoding="utf-8")
            profile = root / "layout.json"
            profile.write_text(json.dumps({"reviewed":False,"margins_mm":[20]*4}), encoding="utf-8")
            with self.assertRaises(ValueError):
                new_report("scientific-article",root/"paper",meta,profile)
            self.assertFalse((root/"paper").exists())
            profile.write_text(json.dumps({"reviewed":True,"margins_mm":[20]*4}), encoding="utf-8")
            result = new_report("scientific-article",root/"paper",meta,profile)
            self.assertTrue(result.is_file())
            actual = (root/"paper/metadata.tex").read_text(encoding="utf-8")
            self.assertIn(r"AI \& ML\_100\% \textbackslash{}input\{bad\}",actual)
            self.assertIn(r"\geometry{left=20mm,right=20mm,top=20mm,bottom=20mm}",
                          (root/"paper/layout.tex").read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                new_report("scientific-article",root/"paper")
    def test_docx_profiles(self):
        from docx import Document
        with tempfile.TemporaryDirectory() as tmp:
            for profile in ("classic-technical","scientific-article","lab-report"):
                target = Path(tmp)/profile
                path = new_report(profile,target,backend="docx")
                doc = Document(path)
                self.assertGreater(len(doc.paragraphs), 5)
                self.assertAlmostEqual(doc.sections[0].page_width.mm, 210, places=1)
                self.assertTrue((target/"evidence/claim_ledger.csv").exists())
    def test_inspect_synthetic_pdf(self):
        import fitz
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp)/"fixture.pdf"
            with fitz.open() as doc:
                page = doc.new_page(width=595,height=842)
                for y in range(100,350,15):
                    page.insert_text((60,y),"SYNTHETIC PRIVATE TEXT " * 3,fontsize=10)
                doc.save(file)
            result = inspect_template(file)
            self.assertEqual(result["page_count"],1)
            self.assertTrue(result["requires_manual_review"])
            self.assertIn("10.0",result["central_text_sizes_pdf_pt_by_chars"])
            self.assertNotIn("SYNTHETIC PRIVATE TEXT",json.dumps(result))
