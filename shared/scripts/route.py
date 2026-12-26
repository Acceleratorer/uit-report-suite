"""Conservative routing hints; this is not an LLM or a grading policy."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

REGISTRY = Path(__file__).resolve().parents[1] / "courses/registry.json"
ROUTES = {
    "lab": ("uit-lab-report", "lab-report"),
    "project": ("uit-do-an", "classic-technical"),
    "survey": ("uit-tieu-luan", "classic-technical"),
    "research": ("uit-nckh", "scientific-article"),
    "review": ("uit-report-qa", "preserve-existing"),
    "docx": ("vietnamese-docx", "academic-docx"),
}
# Generic "đồ án", "báo cáo", and a course code alone are intentionally insufficient.
SIGNALS = {
    "lab": r"\b(?:lab|laboratory|thuc hanh|bai tap)\b",
    "project": r"\b(?:trien khai|cai dat|xay dung he thong|software project|deployment)\b",
    "survey": r"\b(?:tieu luan|literature review|survey|tong quan tai lieu)\b",
    "research": r"\b(?:kaggle|nghien cuu thuc nghiem|scientific paper|research paper|ablation|thuc nghiem mo hinh)\b",
    "review": r"\b(?:ra soat|review only|kiem tra bao cao|kiem tra pdf|soat loi)\b",
    "docx": r"\b(?:docx|word document|microsoft word|file word|van ban word|bao cao word)\b",
}


def normalize(text):
    text = unicodedata.normalize("NFD", text.casefold().replace("đ","d"))
    return "".join(c for c in text if not unicodedata.combining(c))


def registry():
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def route(request, kind=None, course=None, has_sample=False):
    courses = registry()["courses"]
    detected = sorted(set(re.findall(r"\b[A-Z]{2}\d{3}\b", request.upper())))
    if course:
        course = course.upper()
        if not re.fullmatch(r"[A-Z]{2}\d{3}", course):
            raise ValueError("Course code must look like CS116")
        detected = [course]
    selected_course = detected[0] if len(detected) == 1 else None
    signals = [name for name, pattern in SIGNALS.items()
               if re.search(pattern, normalize(request))]
    if kind is not None and kind not in ROUTES:
        raise ValueError("Unknown report kind")
    selected = kind or (signals[0] if len(signals) == 1 else None)
    specialist, profile = ROUTES[selected] if selected else (None, None)
    entry = courses.get(selected_course, {})
    from community_registry import candidates
    suggestions = [] if len(detected) > 1 else candidates(selected, selected_course, has_sample)
    return {
        "kind": selected,
        "specialist": specialist,
        "supporting_skills": ["vietnamese-docx"],
        "supporting_skill_policy": "Load vietnamese-docx for Vietnamese or bilingual documents and reports as a secondary style and document-QA layer.",
        "profile": profile,
        "course": selected_course,
        "detected_courses": detected,
        "course_registered": selected_course in courses,
        "kind_signals": signals,
        "course_guidance": entry.get("guidance", {}).get(selected, []),
        "layout_hint": entry.get("sample_hint"),
        "community_profile_candidates": suggestions,
        "layout_action": ("preserve-existing" if selected == "review" else
                          "inspect-supplied-sample" if has_sample else
                          "use-default-if-compatible" if profile else "undetermined"),
        "requires_agent_review": True,
        "routing_ambiguous": selected is None or len(detected) > 1,
        "policy": registry()["policy"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request")
    parser.add_argument("--kind", choices=ROUTES)
    parser.add_argument("--course")
    parser.add_argument("--sample", action="store_true")
    args = parser.parse_args()
    print(json.dumps(route(args.request,args.kind,args.course,args.sample),ensure_ascii=False,indent=2))
