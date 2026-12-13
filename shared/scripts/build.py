"""Compile trusted local LaTeX source; strict mode rejects important warnings."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess


def classify_log(log):
    blockers, warnings = [], []
    for line in log.splitlines():
        low = line.lower()
        if ("missing character:" in low or
            ("undefined" in low and ("citation" in low or "reference" in low)) or
            "multiply defined" in low or "destination with the same identifier" in low):
            blockers.append(line)
        elif "overfull" in low:
            amount = re.search(r"\(([0-9.]+)pt too (?:wide|high)\)", line)
            (blockers if amount and float(amount.group(1)) > 5 else warnings).append(line)
        elif "rerun" in low and "warning" in low:
            warnings.append(line)
    return blockers, warnings


def build(project, strict=False):
    project = Path(project).resolve()
    if not (project / "main.tex").is_file():
        raise FileNotFoundError(project / "main.tex")
    if not shutil.which("latexmk") or not shutil.which("xelatex"):
        raise RuntimeError("Install latexmk and XeLaTeX first")
    (project / "build").mkdir(exist_ok=True)
    subprocess.run(["latexmk", "-g", "-xelatex", "-latexoption=-no-shell-escape",
                    "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
                    "-outdir=build", "main.tex"], cwd=project, check=True)
    pdf = project / "build/main.pdf"
    if not pdf.is_file() or not pdf.stat().st_size:
        raise RuntimeError("Build did not produce a PDF")
    log = (project / "build/main.log").read_text(encoding="utf-8", errors="replace")
    blockers, warnings = classify_log(log)
    for line in blockers:
        print("BLOCKER:", line)
    for line in warnings:
        print("REVIEW:", line)
    if strict and blockers:
        raise RuntimeError(f"{len(blockers)} blocking LaTeX warnings")
    print(f"Compiled: {pdf}. Visual and evidence QA still required.")
    return pdf


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--strict", action="store_true")
    a = p.parse_args()
    build(a.project, a.strict)
