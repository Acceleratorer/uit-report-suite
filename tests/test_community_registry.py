import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from community_registry import load, validate, candidates, create
from route import route


class RegistryTests(unittest.TestCase):
    def test_registry(self):
        data=load()
        self.assertTrue({"cs116-research-article", "nt536-technical-project", "generic-practical-lab"} <= set(data))
        self.assertIn("cs116-research-article", {p["id"] for p in candidates("research","CS116")})
        self.assertIn("generic-practical-lab", {p["id"] for p in candidates("lab","CS116")})
        self.assertEqual(candidates("research","ZZ999"),[])
        self.assertEqual(candidates("review","CS116"),[])
        self.assertTrue(candidates("research","CS116",True)[0]["requires_explicit_review"])

    def test_reject_untrusted_values(self):
        original=load()["cs116-research-article"]
        for key,value in [("id","../evil"),("base_profile","../../other"),("schema",True),
                          ("layout",{"main_font":r"\input{bad}"}),("layout",{"margins_mm":[20,20,True,20]}),
                          ("layout",{"margins_mm":[20,20,100,20]}),("layout",{"shell":"cmd"})]:
            item=copy.deepcopy(original)
            item[key]=value
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                validate(item)
        item=copy.deepcopy(original)
        item["provenance"]["redistribution_confirmed"]=False
        with self.assertRaises(ValueError):
            validate(item)
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp)/"wrong.json").write_text(json.dumps(original),encoding="utf-8")
            with self.assertRaises(ValueError):
                load(tmp)

    def test_create_and_priority(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/"paper"
            with self.assertRaises(ValueError):
                create("cs116-research-article",output)
            self.assertFalse(output.exists())
            self.assertTrue(create("cs116-research-article",output,True).exists())
            self.assertTrue((output/"community-profile.json").exists())
            self.assertIn("left=20mm",(output/"layout.tex").read_text(encoding="utf-8"))
            with self.assertRaises(FileExistsError):
                create("cs116-research-article",output,True)
            doc=Path(tmp)/"word"
            self.assertTrue(create("generic-practical-lab",doc,True,backend="docx").exists())
        result=route("Đồ án Kaggle CS116",has_sample=True)
        self.assertEqual(result["layout_action"],"inspect-supplied-sample")
        self.assertIn("cs116-research-article", {p["id"] for p in result["community_profile_candidates"]})
        self.assertEqual(route("Lab Kaggle CS116")["community_profile_candidates"],[])
        self.assertEqual(route("Lab IT005 và IT010")["community_profile_candidates"],[])
