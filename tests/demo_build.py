"""Generate and compile real synthetic examples, retaining artifacts."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from demo import create_demo
from demo_experiments import EXPERIMENTS
from build import build
from pdf_qa import inspect

if __name__ == "__main__":
    out=Path(sys.argv[1])
    for profile in EXPERIMENTS:
        project=out/profile
        create_demo(profile,project)
        pdf=build(project,strict=True)
        qa=inspect(pdf,project/"qa",render=True)
        assert qa["page_count"]>0
        assert not any(p["todo_count"] or p["replacement_characters"] for p in qa["pages"]),profile
