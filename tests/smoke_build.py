"""Compile each profile with a real BibTeX citation and inspect its PDF."""
import json
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared/scripts"))
from scaffold import scaffold
from build import build
from pdf_qa import inspect

def run(output):
    profiles = json.loads((ROOT / "shared/templates/registry.json").read_text(encoding="utf-8"))["profiles"]
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for profile in profiles:
        project = output / profile
        scaffold(profile, project)
        # Synthetic smoke fixture only; no research or student claims.
        meta = (project / "metadata.tex").read_text(encoding="utf-8")
        for placeholder, value in {"Tên đề tài":"Kiểm tra định dạng", "Tên ngắn":"Kiểm tra",
            "Môn học và mã lớp":"CS000", "Khoa":"Khoa thử nghiệm", "Họ tên và MSSV":"Tác giả mẫu",
            "Giảng viên":"Giảng viên mẫu", "Nhóm hoặc cá nhân":"Bản thử nghiệm", "tháng/năm":"12/2026"}.items():
            meta = meta.replace(f"[TODO: {placeholder}]", value)
        (project / "metadata.tex").write_text(meta, encoding="utf-8")
        for name in ("abstract", "body"):
            file = project / "sections" / f"{name}.tex"
            file.write_text(file.read_text(encoding="utf-8").replace("[TODO: Tóm tắt dựa trên bằng chứng.]",
                "Bản thử nghiệm định dạng tiếng Việt.").replace("[TODO: Nội dung và bằng chứng.]",
                "Kiểm tra tiếng Việt: dữ liệu, cấu trúc, kết quả. Công thức $x^2 + y^2 = 1$. "
                "Tham chiếu tài liệu \\cite{lamport1994}."),
                encoding="utf-8")
        (project / "sections/references.tex").write_text(
            "\\bibliographystyle{unsrt}\n\\bibliography{references}\n", encoding="utf-8")
        (project / "references.bib").write_text(
            "@book{lamport1994,author={Leslie Lamport},title={LaTeX: A Document Preparation System},"
            "year={1994},publisher={Addison-Wesley}}\n", encoding="utf-8")
        pdf = build(project, strict=True)
        result = inspect(pdf, project / "qa", render=True)
        assert result["page_count"] > 0, profile
        assert not any(p["todo_count"] or p["replacement_characters"] for p in result["pages"]), profile
        print(f"PASS smoke {profile}: {result['page_count']} pages; visual inspection still pending")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python tests/smoke_build.py NEW_OUTPUT_DIRECTORY")
    run(sys.argv[1])
