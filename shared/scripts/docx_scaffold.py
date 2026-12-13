"""Create a basic editable Word draft, not a replica of a lecturer's template."""
from pathlib import Path

HEADINGS = {
    "classic-technical": ["Cơ sở lý thuyết", "Mô hình triển khai", "Hiện thực", "Kết quả và hướng phát triển"],
    "scientific-article": ["Giới thiệu", "Phát biểu bài toán và phân tích dữ liệu", "Phương pháp và lộ trình", "Kết quả thực nghiệm", "Kết luận"],
    "lab-report": ["Mục tiêu", "Môi trường", "Bài tập và kết quả", "Nhận xét"],
}


def create_docx(profile, output, values, overrides):
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Mm, Pt
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    margins = overrides.get("margins_mm", {
        "classic-technical": [30,20,20,20],
        "scientific-article": [20,20,20,20],
        "lab-report": [25,25,25,25],
    }[profile])
    section.left_margin, section.right_margin, section.top_margin, section.bottom_margin = (
        Mm(x) for x in margins)
    # Word fonts are separate defaults, not a promise of LaTeX parity.
    font = overrides.get("main_font", "Times New Roman")
    size = {"classic-technical":13,"scientific-article":10,"lab-report":11}[profile]
    for style_name, pt in [("Normal",size),("Heading 1",size+3),("Heading 2",size+1),("Title",20)]:
        style = doc.styles[style_name]
        style.font.name = font
        style.font.size = Pt(pt)
        style.paragraph_format.space_after = Pt(6)
    normal = doc.styles["Normal"].paragraph_format
    normal.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    normal.line_spacing = 1.5 if profile == "classic-technical" else 1.15

    def centered(text, style=None):
        p = doc.add_paragraph(text, style=style)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return p

    if profile == "classic-technical":
        centered("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH")
        centered("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN")
        centered(values["faculty"])
        centered("BÁO CÁO ĐỒ ÁN MÔN HỌC")
    centered(values["title"], "Title")
    for key in ("course", "author", "instructor", "group", "date"):
        centered(("GVHD: " if key == "instructor" else "") + values[key])
    if profile == "classic-technical":
        doc.add_page_break()
        doc.add_heading("Nhận xét của giảng viên", 1)
        doc.add_paragraph("[TODO: Trang nhận xét theo yêu cầu môn học.]")
        doc.add_page_break()
    if profile != "lab-report":
        doc.add_heading("Tóm tắt" if profile == "classic-technical" else "Abstract", 1)
        doc.add_paragraph("[TODO: Tóm tắt dựa trên bằng chứng.]")
    if profile == "classic-technical":
        doc.add_page_break()
        doc.add_paragraph("MỤC LỤC", style="Title")
        field = OxmlElement("w:fldSimple")
        field.set(qn("w:instr"), 'TOC \\o "1-2" \\h \\z \\u')
        doc.add_paragraph()._p.append(field)
    for heading in HEADINGS[profile]:
        p = doc.add_heading(heading, 1)
        if profile == "classic-technical":
            p.paragraph_format.page_break_before = True
        doc.add_paragraph("[TODO: Nội dung và bằng chứng.]")
    doc.add_heading("Tài liệu tham khảo", 1)
    doc.add_paragraph("[TODO: Nguồn đã kiểm chứng.]")
    doc.core_properties.author = ""
    doc.core_properties.title = "UIT academic report draft"
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    (output / "evidence").mkdir()
    (output / "evidence/claim_ledger.csv").write_text(
        "claim,source,locator,version,value,status,notes\n", encoding="utf-8")
    doc.save(output / "report.docx")
    (output / "HANDOFF.md").write_text(
        f"# Draft\n\nProfile: {profile}; backend: Word.\n"
        "Update automatic fields in Word, verify fonts, complete TODOs and evidence, "
        "export PDF, inspect all pages. Word/PDF visual parity has not been verified.\n",
        encoding="utf-8")
    return output / "report.docx"
