"""Build trusted built-in community profile scaffolds, using the normal strict builder."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"shared/scripts"))
from community_registry import load,create
from build import build
from pdf_qa import inspect

if __name__=="__main__":
    output=Path(sys.argv[1])
    for profile in load():
        project=output/profile
        create(profile,project,reviewed=True)
        pdf=build(project,strict=True)
        qa=inspect(pdf,project/"qa",render=True)
        assert qa["page_count"]>0
        assert not any(page["replacement_characters"] for page in qa["pages"])
        # Draft TODO placeholders are expected in scaffold smoke tests.
