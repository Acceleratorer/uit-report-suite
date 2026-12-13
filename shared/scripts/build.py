"""Compile an existing LaTeX project and report actual status."""
import argparse
from pathlib import Path
import shutil
import subprocess

def build(project):
    project = Path(project).resolve()
    if not (project / "main.tex").is_file():
        raise FileNotFoundError(project / "main.tex")
    if not shutil.which("latexmk") or not shutil.which("xelatex"):
        raise RuntimeError("Install latexmk and XeLaTeX first")
    (project / "build").mkdir(exist_ok=True)
    subprocess.run(["latexmk", "-xelatex", "-interaction=nonstopmode",
                    "-halt-on-error", "-file-line-error", "-outdir=build",
                    "main.tex"], cwd=project, check=True)
    pdf = project / "build/main.pdf"
    if not pdf.is_file() or not pdf.stat().st_size:
        raise RuntimeError("Build did not produce a PDF")
    log = (project / "build/main.log").read_text(encoding="utf-8", errors="replace")
    for line in log.splitlines():
        if any(x in line for x in ("Overfull", "Missing character", "undefined", "Rerun")):
            print("REVIEW:", line)
    print(f"Compiled: {pdf}. Visual and evidence QA still required.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    build(p.parse_args().project)
