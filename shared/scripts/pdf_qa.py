"""Inspect PDF geometry/text and render pages. Human visual/evidence review is separate."""
import argparse
from collections import Counter
import json
from pathlib import Path
import fitz


def inspect(pdf, output, render=False, dpi=120):
    pdf, output = Path(pdf), Path(output)
    output.mkdir(parents=True, exist_ok=True)
    summary = {"file": pdf.name, "pages": [], "font_usage": {},
               "visual_review": "NOT RUN", "scientific_evidence_review": "NOT RUN"}
    fonts = Counter()
    with fitz.open(pdf) as doc:
        if doc.is_encrypted:
            raise ValueError("Encrypted PDF is not supported")
        for page in doc:
            spans = [s for b in page.get_text("dict")["blocks"] if b["type"] == 0
                     for line in b["lines"] for s in line["spans"] if s["text"].strip()]
            for s in spans:
                fonts[f'{s["font"]} @ {s["size"]:.1f}pt'] += len(s["text"])
            text = page.get_text()
            rect = page.rect
            outliers = sum(1 for s in spans if not
                           (rect + (-1, -1, 1, 1)).contains(fitz.Rect(s["bbox"])))
            summary["pages"].append({"number": page.number + 1,
                "width_pt": round(rect.width, 2), "height_pt": round(rect.height, 2),
                "text_characters": len(text.strip()), "todo_count": text.upper().count("TODO"),
                "replacement_characters": text.count("\ufffd"), "out_of_bounds_spans": outliers})
            if render:
                page.get_pixmap(dpi=dpi, alpha=False).save(output / f"page-{page.number+1:03d}.png")
        summary["page_count"] = len(doc)
    summary["font_usage"] = dict(fonts.most_common())
    summary["rendered"] = render
    summary["flags"] = [f"page {p['number']}: {key}={p[key]}" for p in summary["pages"]
                        for key in ("todo_count", "replacement_characters", "out_of_bounds_spans") if p[key]]
    summary["flags"] += [f"page {p['number']}: no extracted text (inspect image or blank page)"
                         for p in summary["pages"] if not p["text_characters"]]
    (output / "report.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--render", action="store_true")
    p.add_argument("--dpi", type=int, default=120, choices=range(72, 301))
    p.add_argument("--strict", action="store_true", help="Fail on extracted TODO/replacement/out-of-bounds text")
    a = p.parse_args()
    result = inspect(a.pdf, a.output, a.render, a.dpi)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if a.strict and any(p[k] for p in result["pages"] for k in
                        ("todo_count", "replacement_characters", "out_of_bounds_spans")):
        raise SystemExit(1)
