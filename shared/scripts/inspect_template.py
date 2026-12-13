"""Extract layout observations from a local PDF, without exporting its text."""
from collections import Counter
import json
from pathlib import Path
from statistics import median
import argparse


def inspect_template(path):
    import fitz
    fonts, sizes, geometry = Counter(), Counter(), Counter()
    pages, bounds = [], []
    with fitz.open(path) as doc:
        if doc.is_encrypted:
            raise ValueError("Encrypted PDF is not supported")
        for page in doc:
            w, h = page.rect.width, page.rect.height
            geometry[(round(w * 25.4 / 72, 1), round(h * 25.4 / 72, 1))] += 1
            spans = [s for b in page.get_text("dict")["blocks"] if b["type"] == 0
                     for line in b["lines"] for s in line["spans"] if s["text"].strip()]
            central = [s for s in spans if s["bbox"][1] >= .08*h and s["bbox"][3] <= .92*h]
            for s in central:
                weight = len(s["text"].strip())
                fonts[s["font"]] += weight
                sizes[round(s["size"], 1)] += weight
            # Per-page bounds only when enough central text exists.
            if sum(len(s["text"]) for s in central) >= 400:
                bounds.append((min(s["bbox"][0] for s in central),
                               w-max(s["bbox"][2] for s in central)))
            pages.append({"page": page.number+1, "rotation": page.rotation,
                          "text_chars": sum(len(s["text"]) for s in spans),
                          "central_text_chars": sum(len(s["text"]) for s in central)})
    return {
        "schema": 1, "page_count": len(pages),
        "paper_sizes_mm": [{"width": w, "height": h, "pages": n}
                           for (w,h),n in geometry.most_common()],
        "central_text_fonts_by_chars": dict(fonts.most_common(12)),
        "central_text_sizes_pdf_pt_by_chars": {str(k):v for k,v in sizes.most_common(12)},
        "observed_horizontal_ink_insets_mm": (
            {"left": round(median(x[0] for x in bounds)*25.4/72, 1),
             "right": round(median(x[1] for x in bounds)*25.4/72, 1),
             "sample_pages": len(bounds)} if bounds else None),
        "pages": pages,
        "requires_manual_review": True,
        "limitations": [
            "Ink insets are not exact document margins; headers, floats and columns can distort them.",
            "PDF font names and point sizes may differ from source font family and TeX sizes.",
            "No inference of chapters, front matter, line spacing or actual lecturer requirements.",
            "Scanned pages may have no usable text. No OCR or sample text is exported.",
            "Rotated or mixed-size pages need manual inspection."
        ]
    }


def save_observations(pdf, output):
    result = inspect_template(pdf)
    with Path(output).open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pdf", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    save_observations(a.pdf, a.output)
