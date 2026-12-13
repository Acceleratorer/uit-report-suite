"""Local regression and paired report evaluation; never invokes a model automatically."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean
import subprocess
import sys
import tempfile

from route import route
from demo import create_demo
from demo_experiments import EXPERIMENTS

ROOT = Path(__file__).resolve().parents[1] / "benchmark"


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def routing():
    rows = []
    for case in read_json(ROOT / "routing.json")["cases"]:
        actual = route(case["request"], **case["options"])
        mismatches = {key: {"expected": value, "actual": actual.get(key)}
                      for key, value in case["expected"].items() if actual.get(key) != value}
        rows.append({"id": case["id"], "pass": not mismatches, "mismatches": mismatches})
    passed = sum(row["pass"] for row in rows)
    return {"passed": passed, "total": len(rows), "accuracy": passed / len(rows), "cases": rows,
            "scope": "Public deterministic keyword regression, not model routing accuracy."}


def reproducibility():
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for profile in EXPERIMENTS:
            project = Path(tmp) / profile
            create_demo(profile, project)
            output = project / "evidence/recomputed.json"
            subprocess.run([sys.executable, str(project / "evidence/run_demo.py"),
                            profile, str(output)], check=True)
            original = read_json(project / "evidence/results.json")
            repeated = read_json(output)
            rows.append({"profile": profile, "exact_json_match": original == repeated,
                         "checks_pass": all(repeated["checks"].values())})
    return {"passed": sum(r["exact_json_match"] and r["checks_pass"] for r in rows),
            "total": len(rows), "cases": rows, "scope": "Synthetic demo replay only."}


def regressions():
    return {"schema": 1, "routing": routing(), "reproducibility": reproducibility(),
            "live_model_evaluation": "NOT RUN", "visual_review": "NOT RUN"}


def numeric(value, label, integer=False):
    if type(value) not in (int,float) or not math.isfinite(value) or value < 0:
        raise ValueError(f"{label} must be a finite nonnegative number")
    if integer and type(value) is not int:
        raise ValueError(f"{label} must be an integer")
    return value


def compare(data):
    """Score completed matched pairs only; report missing measurements, never impute."""
    rubric = read_json(ROOT / "rubric.json")
    criteria, flags = set(rubric["criteria"]), set(rubric["critical_flags"])
    if data.get("schema") != 1 or not isinstance(data.get("pairs"), list):
        raise ValueError("Expected schema=1 and pairs array")
    pairs = data["pairs"]
    if not pairs:
        raise ValueError("No completed pairs; no measured model effect")
    seen, rows = set(), []
    for pair in pairs:
        key = (pair["task_id"], pair["trial"])
        if not isinstance(key[0],str) or not key[0].strip() or type(key[1]) is not int or key[1] < 1:
            raise ValueError("task_id and positive integer trial required")
        if key in seen:
            raise ValueError(f"Duplicate pair {key}")
        seen.add(key)
        if pair.get("blinded_review") is not True:
            raise ValueError(f"Blind review required for {key}")
        record = {"task_id":key[0], "trial":key[1]}
        configs = []
        for arm in ("baseline","suite"):
            run = pair[arm]
            config = run["conditions"]
            required = {"model","effort","tool_policy","input_sha256","budget","runtime","prompt_sha256"}
            if not isinstance(config,dict) or set(config) != required:
                raise ValueError(f"Missing matched conditions for {key}/{arm}")
            if any(not isinstance(config[k],str) or not config[k].strip() for k in required):
                raise ValueError("Conditions must be nonempty strings")
            for k in ("input_sha256","prompt_sha256"):
                if len(config[k]) != 64 or any(c not in "0123456789abcdef" for c in config[k]):
                    raise ValueError(f"{k} must be a lowercase SHA-256")
            configs.append({k:v for k,v in config.items() if k!="prompt_sha256"})
            if not isinstance(run.get("artifact_ref"),str) or not run["artifact_ref"].strip():
                raise ValueError("Artifact reference required")
            scores = run["scores"]
            if set(scores) != criteria or any(type(v) is not int or v not in (0,1,2) for v in scores.values()):
                raise ValueError("Every rubric criterion requires an integer 0–2")
            critical = run["critical_flags"]
            if not isinstance(critical,list) or not set(critical) <= flags or len(critical)!=len(set(critical)):
                raise ValueError("Unknown or duplicate critical flag")
            if not isinstance(run.get("review_ref"),str) or not run["review_ref"].strip():
                raise ValueError("Reviewer evidence reference required")
            tokens = run.get("tokens")
            elapsed = run.get("elapsed_seconds")
            record[arm] = {"score":100*sum(scores.values())/(2*len(criteria)),
                           "criteria":scores,"critical_flags":critical,
                           "eligible":not critical,
                           "tokens":numeric(tokens,"tokens",True) if tokens is not None else None,
                           "elapsed_seconds":numeric(elapsed,"elapsed_seconds") if elapsed is not None else None}
        if configs[0]!=configs[1]:
            raise ValueError(f"Mismatched experimental conditions for {key}")
        record["score_delta"] = record["suite"]["score"] - record["baseline"]["score"]
        rows.append(record)
    metrics = {}
    for name in ("tokens","elapsed_seconds"):
        differences = [x["suite"][name]-x["baseline"][name] for x in rows
                       if x["suite"][name] is not None and x["baseline"][name] is not None]
        metrics[name] = {"mean_paired_delta":mean(differences) if differences else None,
                         "measured_pairs":len(differences)}
    return {"schema":1,"pairs":len(rows),"mean_paired_score_delta":mean(x["score_delta"] for x in rows),
            "baseline_mean":mean(x["baseline"]["score"] for x in rows),
            "suite_mean":mean(x["suite"]["score"] for x in rows),
            "critical_free_counts":{a:sum(x[a]["eligible"] for x in rows) for a in ("baseline","suite")},
            "criterion_mean_delta":{c:mean(x["suite"]["criteria"][c]-x["baseline"]["criteria"][c] for x in rows)
                                    for c in sorted(criteria)},
            "cost_metrics":metrics,"results":rows,
            "limitations":["Descriptive paired results only; not causal proof or statistical significance.",
                           "Reviewer attestations and artifact references are not independently verified by this script.",
                           "Critical flags are reported separately; high score cannot imply submission readiness."]}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    r=sub.add_parser("regression")
    r.add_argument("--output",type=Path)
    c=sub.add_parser("compare")
    c.add_argument("input",type=Path)
    c.add_argument("--output",type=Path)
    a=p.parse_args()
    result=regressions() if a.command=="regression" else compare(read_json(a.input))
    text=json.dumps(result,ensure_ascii=False,indent=2)
    if a.output:
        with a.output.open("x",encoding="utf-8") as stream:
            stream.write(text+"\n")
    print(text)
    if a.command=="regression" and any(result[k]["passed"]!=result[k]["total"]
                                      for k in ("routing","reproducibility")):
        raise SystemExit(1)


if __name__=="__main__":
    main()
