"""Validated plain-text metadata and explicitly reviewed layout overrides."""
import json
import math
from pathlib import Path
import re

FIELDS = {
    "title": ("ReportTitle", "Tên đề tài"),
    "short_title": ("ShortTitle", "Tên ngắn"),
    "course": ("Course", "Môn học và mã lớp"),
    "faculty": ("Faculty", "Khoa"),
    "author": ("Author", "Họ tên và MSSV"),
    "instructor": ("Instructor", "Giảng viên"),
    "group": ("Group", "Nhóm hoặc cá nhân"),
    "date": ("ReportDate", "tháng/năm"),
}
ESCAPES = {
    "\\": r"\textbackslash{}", "{": r"\{", "}": r"\}",
    "$": r"\$", "&": r"\&", "#": r"\#", "%": r"\%",
    "_": r"\_", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def read_object(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Configuration must be a JSON object")
    return data


def metadata(path=None):
    data = read_object(path) if path else {}
    unknown = set(data) - set(FIELDS)
    if unknown:
        raise ValueError(f"Unknown metadata keys: {sorted(unknown)}")
    result = {}
    for key, (_, label) in FIELDS.items():
        value = data.get(key, "")
        if not isinstance(value, str) or any(ord(c) < 32 for c in value):
            raise ValueError(f"{key} must be single-line plain text")
        result[key] = value.strip() or f"[TODO: {label}]"
    return result


def tex_escape(text):
    return "".join(ESCAPES.get(c, c) for c in text)


def write_metadata(project, values):
    lines = [r"\newcommand{" + "\\" + macro + "}{" + tex_escape(values[key]) + "}"
             for key, (macro, _) in FIELDS.items()]
    (Path(project) / "metadata.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def layout(path=None):
    data = read_object(path) if path else {}
    if not path:
        return {}
    if set(data) - {"reviewed", "margins_mm", "main_font"}:
        raise ValueError("Only reviewed, margins_mm and main_font are supported")
    if data.get("reviewed") is not True:
        raise ValueError("Review the layout manually and set reviewed=true")
    result = {}
    if "margins_mm" in data:
        margins = data["margins_mm"]
        if (not isinstance(margins, list) or len(margins) != 4 or
            any(type(x) not in (int, float) or not math.isfinite(x) or not 10 <= x <= 50
                for x in margins)):
            raise ValueError("margins_mm must contain [left,right,top,bottom], each 10–50")
        result["margins_mm"] = margins
    if "main_font" in data:
        font = data["main_font"]
        if not isinstance(font, str) or not re.fullmatch(r"[A-Za-z0-9 .-]{1,100}", font.strip()):
            raise ValueError("Use a plain installed font family name")
        result["main_font"] = font.strip()
    return result


def write_layout(project, values):
    lines = ["% Explicitly reviewed overrides; layout measurements are not requirements."]
    if "margins_mm" in values:
        options = ",".join(f"{key}={value}mm" for key, value in
                           zip(("left", "right", "top", "bottom"), values["margins_mm"]))
        lines.append(r"\geometry{" + options + "}")
    if "main_font" in values:
        font = values["main_font"]
        lines.append(r"\IfFontExistsTF{" + font + r"}{\setmainfont{" + font +
                     r"}}{\PackageWarningNoLine{uit-report}{Requested font unavailable; keeping profile font}}")
    (Path(project) / "layout.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
