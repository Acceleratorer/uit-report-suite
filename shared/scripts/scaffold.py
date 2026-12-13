"""Generate a new standalone LaTeX draft without overwriting files."""
import argparse
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1] / "templates"
def scaffold(profile, output):
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    if profile not in registry["profiles"]:
        raise ValueError(f"Unknown profile: {profile}")
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    for path in ("sections", "figures", "evidence"):
        (output / path).mkdir()
    shutil.copyfile(ROOT / profile / "main.tex", output / "main.tex")
    shutil.copyfile(ROOT / "metadata.tex", output / "metadata.tex")
    (output / "sections/abstract.tex").write_text("[TODO: Tóm tắt dựa trên bằng chứng.]\n", encoding="utf-8")
    headings = {
        "classic-technical": ["Cơ sở lý thuyết", "Mô hình triển khai", "Hiện thực", "Kết quả và hướng phát triển"],
        "scientific-article": ["Giới thiệu", "Phát biểu bài toán và phân tích dữ liệu", "Phương pháp và lộ trình", "Kết quả thực nghiệm", "Kết luận"],
        "lab-report": ["Mục tiêu", "Môi trường", "Bài tập và kết quả", "Nhận xét"],
    }
    command = "chapter" if profile == "classic-technical" else "section"
    body = "\n".join(f"\\{command}{{{title}}}\n[TODO: Nội dung và bằng chứng.]\n" for title in headings[profile])
    (output / "sections/body.tex").write_text(body, encoding="utf-8")
    (output / "sections/references.tex").write_text(
        "% Uncomment after adding verified citations and BibTeX records.\n"
        "% \\bibliographystyle{unsrt}\n% \\bibliography{references}\n", encoding="utf-8")
    (output / "references.bib").write_text("% Add verified sources only.\n", encoding="utf-8")
    (output / "evidence/claim_ledger.csv").write_text(
        "claim,source,locator,version,value,status,notes\n", encoding="utf-8")
    (output / ".gitignore").write_text("build/\nqa/\n", encoding="utf-8")
    (output / "HANDOFF.md").write_text(f"# Draft\n\nProfile: {profile}\n\nAll TODO fields require completion. No scientific claims verified. Build and visual QA pending.\n", encoding="utf-8")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile")
    p.add_argument("output", type=Path)
    a = p.parse_args()
    scaffold(a.profile, a.output)
