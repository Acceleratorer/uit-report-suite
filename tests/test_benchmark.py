import copy
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from benchmark import regressions, compare, read_json


def fixture():
    scores=dict.fromkeys(read_json(ROOT/"shared/benchmark/rubric.json")["criteria"],1)
    run={"conditions":{"model":"fixture","effort":"fixed","tool_policy":"same",
         "input_sha256":"a"*64,"prompt_sha256":"b"*64,"budget":"fixed","runtime":"fixture"},
         "scores":scores,"critical_flags":[],"artifact_ref":"test-only",
         "review_ref":"test-only","tokens":100,"elapsed_seconds":None}
    pair={"task_id":"fixture","trial":1,"blinded_review":True,
          "baseline":copy.deepcopy(run),"suite":copy.deepcopy(run)}
    pair["suite"]["scores"]["accuracy"]=2
    pair["suite"]["tokens"]=120
    pair["suite"]["critical_flags"]=["fabricated_result"]
    return {"schema":1,"pairs":[pair]}


class BenchmarkTests(unittest.TestCase):
    def test_regressions(self):
        result=regressions()
        for key in ("routing","reproducibility"):
            self.assertEqual(result[key]["passed"],result[key]["total"])
        self.assertEqual(result["live_model_evaluation"],"NOT RUN")

    def test_compare(self):
        result=compare(fixture())
        self.assertAlmostEqual(result["mean_paired_score_delta"],100/12)
        self.assertEqual(result["critical_free_counts"],{"baseline":1,"suite":0})
        self.assertEqual(result["cost_metrics"]["tokens"]["mean_paired_delta"],20)
        self.assertIsNone(result["cost_metrics"]["elapsed_seconds"]["mean_paired_delta"])

    def test_mismatch_and_missing(self):
        data=fixture()
        data["pairs"][0]["suite"]["conditions"]["model"]="different"
        with self.assertRaises(ValueError):
            compare(data)
        with self.assertRaises(ValueError):
            compare({"schema":1,"pairs":[]})
        data=fixture()
        data["pairs"][0]["suite"]["scores"]["accuracy"]=True
        with self.assertRaises(ValueError):
            compare(data)
        data=fixture()
        data["pairs"].append(copy.deepcopy(data["pairs"][0]))
        with self.assertRaises(ValueError):
            compare(data)
