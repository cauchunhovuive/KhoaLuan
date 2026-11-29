"""
Sinh quyển báo cáo KLTN (.docx) từ các file markdown trong report/src/.

Định dạng bám theo file mẫu KLTN_N067_027_Phong_Tran_HK1_25_26.docx:
  - Khổ A4 (21 x 29.7 cm), lề trái 3cm, phải 2cm, trên 2cm, dưới 2cm
  - Times New Roman 13pt, giãn dòng 1.5, căn đều hai bên, thụt đầu dòng 1cm
  - Tiêu đề chương: in đậm 13pt, căn giữa, sang trang mới
  - Tiêu đề mục: in đậm 13pt, thụt lề

Cách dùng:
    python report/build_report.py
Kết quả: BAO_CAO_KLTN.docx ở thư mục gốc dự án.
"""

import os
import re
import glob

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "report", "src")
OUTPUT = os.path.join(ROOT, "BAO_CAO_KLTN.docx")

FONT = "Times New Roman"
SIZE = 13  # pt

TITLE = "XÂY DỰNG HỆ THỐNG THƯƠNG MẠI ĐIỆN TỬ TÍCH HỢP ĐỘNG CƠ GỢI Ý\nPHÂN CỤM KHÁCH HÀNG (K-MEANS) VÀ GỢI Ý THEO PHIÊN"


# --------------------------------------------------------------------------
# Tiện ích XML
# --------------------------------------------------------------------------
def set_font(run, name=FONT, size=SIZE, bold=False, italic=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)


def shade(element, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    element.append(shd)


def table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement("w:%s" % edge)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tbl_pr.append(borders)


def add_page_number_footer(section):
    footer = section.footer
    para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_before = Pt(0)
    para.paragraph_format.space_after = Pt(0)

    run = para.add_run()
    set_font(run, size=12)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    txt = OxmlElement("w:t")
    txt.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    for el in (fld_begin, instr, fld_sep, txt, fld_end):
        run._element.append(el)


def add_toc(container):
    """Chèn mục lục tự động (field TOC). Word sẽ hỏi cập nhật khi mở file."""
    para = container.add_paragraph()
    para.paragraph_format.space_after = Pt(6)
    run = para.add_run()
    set_font(run)

    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = ' TOC \\o "1-3" \\h \\z \\u '
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "Nhấn chuột phải → Update Field (hoặc F9) để cập nhật mục lục."
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    for el in (fld_begin, instr, fld_sep, placeholder, fld_end):
        run._element.append(el)


# --------------------------------------------------------------------------
# Khởi tạo tài liệu
# --------------------------------------------------------------------------
def new_document():
    doc = Document()

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(SIZE)
    rpr = normal.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), FONT)
    pf = normal.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)

    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2)
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.header_distance = Cm(1.2)
    section.footer_distance = Cm(1.2)
    add_page_number_footer(section)

    # heading styles dùng cho mục lục tự động
    h1 = doc.styles["Heading 1"]
    h1.font.name = FONT
    h1.font.size = Pt(SIZE)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0, 0, 0)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(12)
    h1.paragraph_format.line_spacing = 1.5
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    h2.font.name = FONT
    h2.font.size = Pt(SIZE)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0, 0, 0)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.line_spacing = 1.5
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    h3.font.name = FONT
    h3.font.size = Pt(SIZE)
    h3.font.bold = True
    h3.font.italic = True
    h3.font.color.rgb = RGBColor(0, 0, 0)
    h3.paragraph_format.space_before = Pt(6)
    h3.paragraph_format.space_after = Pt(6)
    h3.paragraph_format.line_spacing = 1.5
    h3.paragraph_format.keep_with_next = True

    return doc


# --------------------------------------------------------------------------
# Các khối nội dung
# --------------------------------------------------------------------------
INLINE_RE = re.compile(r"(\*\*.+?\*\*|`.+?`|\*[^*]+?\*)")


def add_runs(para, text, base_bold=False, base_italic=False, size=SIZE):
    for chunk in INLINE_RE.split(text):
        if not chunk:
            continue
        if chunk.startswith("**") and chunk.endswith("**"):
            run = para.add_run(chunk[2:-2])
            set_font(run, size=size, bold=True, italic=base_italic)
        elif chunk.startswith("`") and chunk.endswith("`"):
            run = para.add_run(chunk[1:-1])
            set_font(run, name="Consolas", size=size - 2, bold=base_bold, italic=base_italic)
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            run = para.add_run(chunk[1:-1])
            set_font(run, size=size, bold=base_bold, italic=True)
        else:
            run = para.add_run(chunk)
            set_font(run, size=size, bold=base_bold, italic=base_italic)


def add_body(doc, text, indent=True):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    para.paragraph_format.line_spacing = 1.5
    para.paragraph_format.space_after = Pt(6)
    if indent:
        para.paragraph_format.first_line_indent = Cm(1)
    add_runs(para, text)
    return para


def add_bullet(doc, text, level=0):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    para.paragraph_format.line_spacing = 1.5
    para.paragraph_format.space_after = Pt(3)
    left = Cm(1.0 + 0.8 * level)
    para.paragraph_format.left_indent = left
    para.paragraph_format.first_line_indent = Cm(-0.5)
    marker = "\u2022" if level == 0 else "\u2013"
    run = para.add_run(marker + "\t")
    set_font(run, bold=(level == 0))
    add_runs(para, text)
    return para


def add_code(doc, lines):
    for line in lines:
        para = doc.add_paragraph()
        para.paragraph_format.line_spacing = 1.0
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.space_before = Pt(0)
        para.paragraph_format.left_indent = Cm(0.7)
        shade(para._p.get_or_add_pPr(), "F2F2F2")
        run = para.add_run(line.rstrip() if line.strip() else " ")
        set_font(run, name="Consolas", size=10)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def add_table(doc, rows):
    header, body = rows[0], rows[1:]
    table = doc.add_table(rows=1 + len(body), cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    table_borders(table)

    for j, value in enumerate(header):
        cell = table.cell(0, j)
        cell.text = ""
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_after = Pt(2)
        para.paragraph_format.line_spacing = 1.15
        add_runs(para, value, base_bold=True, size=11)
        shade(cell._tc.get_or_add_tcPr(), "E7E6E6")

    for i, row in enumerate(body, start=1):
        for j in range(len(header)):
            value = row[j] if j < len(row) else ""
            cell = table.cell(i, j)
            cell.text = ""
            para = cell.paragraphs[0]
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.line_spacing = 1.15
            add_runs(para, value, size=11)

    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def add_caption(doc, text):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.paragraph_format.space_after = Pt(10)
    add_runs(para, text, base_italic=True, size=12)


# --------------------------------------------------------------------------
# Bộ phân tích markdown tối giản
# --------------------------------------------------------------------------
def parse_table(lines, i):
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        raw = lines[i].strip()
        raw = raw.strip("|")
        cells = [c.strip() for c in raw.split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            rows.append(cells)
        i += 1
    return rows, i


def render_markdown(doc, text):
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            add_code(doc, block)
            continue

        if stripped.startswith("|"):
            rows, i = parse_table(lines, i)
            if rows:
                add_table(doc, rows)
            continue

        if stripped.startswith("# "):
            heading = doc.add_paragraph(style="Heading 1")
            heading.paragraph_format.page_break_before = True
            add_runs(heading, stripped[2:].strip(), base_bold=True)
            i += 1
            continue

        if stripped.startswith("## "):
            heading = doc.add_paragraph(style="Heading 2")
            add_runs(heading, stripped[3:].strip(), base_bold=True)
            i += 1
            continue

        if stripped.startswith("### "):
            heading = doc.add_paragraph(style="Heading 3")
            add_runs(heading, stripped[4:].strip(), base_bold=True, base_italic=True)
            i += 1
            continue

        if stripped.startswith("!cap "):
            add_caption(doc, stripped[5:].strip())
            i += 1
            continue

        if stripped.startswith("> "):
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.left_indent = Cm(1)
            para.paragraph_format.right_indent = Cm(0.5)
            para.paragraph_format.line_spacing = 1.5
            add_runs(para, stripped[2:].strip(), base_italic=True)
            i += 1
            continue

        if line.startswith("  - ") or line.startswith("    - "):
            add_bullet(doc, stripped[2:].strip(), level=1)
            i += 1
            continue

        if stripped.startswith("- "):
            add_bullet(doc, stripped[2:].strip(), level=0)
            i += 1
            continue

        add_body(doc, stripped)
        i += 1


# --------------------------------------------------------------------------
# Phần đầu quyển báo cáo
# --------------------------------------------------------------------------
def add_cover(doc):
    def line(text="", size=SIZE, bold=False, italic=False, space_after=0, space_before=0):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.line_spacing = 1.3
        para.paragraph_format.space_after = Pt(space_after)
        para.paragraph_format.space_before = Pt(space_before)
        run = para.add_run(text)
        set_font(run, size=size, bold=bold, italic=italic)
        return para

    line("TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP THÀNH PHỐ HỒ CHÍ MINH", size=14, bold=True)
    line("KHOA CÔNG NGHỆ THÔNG TIN", size=14, bold=True, space_after=18)
    line("-----🙞🙞-----", size=13)
    line(space_after=60)
    line("KHÓA LUẬN TỐT NGHIỆP", size=16, bold=True, space_after=24)
    for part in TITLE.split("\n"):
        line(part, size=16, bold=True, space_after=6)
    line("Ngành: Khoa học máy tính", size=13, space_after=48, space_before=18)
    line("Giảng viên hướng dẫn: …………………………………", size=13, space_after=6)
    line("Sinh viên thực hiện: …………………………………", size=13, space_after=6)
    line("Mã số sinh viên: …………………………………", size=13, space_after=6)
    line("Lớp: …………………………………", size=13, space_after=60)
    line("TP. Hồ Chí Minh, tháng … năm 2026", size=13, bold=True)

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def add_front_matter(doc):
    # Lời cảm ơn
    heading = doc.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading.paragraph_format.space_after = Pt(12)
    run = heading.add_run("LỜI CẢM ƠN")
    set_font(run, bold=True)

    for text in [
        "Trước tiên, nhóm thực hiện xin gửi lời cảm ơn chân thành đến quý thầy, cô Trường Đại học "
        "Công nghiệp Thành phố Hồ Chí Minh, những người đã truyền đạt nền tảng kiến thức và tạo điều "
        "kiện thuận lợi để nhóm hoàn thành khóa luận tốt nghiệp này.",
        "Nhóm xin bày tỏ lòng biết ơn sâu sắc đến giảng viên hướng dẫn, người đã định hướng đề tài, "
        "góp ý về kiến trúc hệ thống, mô hình gợi ý và tận tình chỉ bảo trong suốt quá trình thực hiện.",
        "Nhóm cũng xin cảm ơn quý thầy, cô trong Hội đồng phản biện đã dành thời gian đọc, nhận xét và "
        "góp ý để đề tài được hoàn thiện hơn. Những ý kiến đóng góp đó giúp nhóm nhìn lại hạn chế của "
        "sản phẩm và định hướng phát triển tiếp theo.",
        "Mặc dù đã cố gắng, khóa luận khó tránh khỏi thiếu sót. Nhóm rất mong tiếp tục nhận được góp ý "
        "của quý thầy, cô để đề tài mang lại giá trị thực tiễn cao hơn.",
    ]:
        add_body(doc, text)

    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    para.paragraph_format.space_before = Pt(18)
    run = para.add_run("Nhóm thực hiện đề tài")
    set_font(run, italic=True, bold=True)

    # Mục lục
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    heading = doc.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading.paragraph_format.space_after = Pt(12)
    run = heading.add_run("MỤC LỤC")
    set_font(run, bold=True)

    add_toc(doc)

    # Danh mục từ viết tắt
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    heading = doc.add_paragraph()
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    heading.paragraph_format.space_after = Pt(12)
    run = heading.add_run("DANH MỤC TỪ VIẾT TẮT")
    set_font(run, bold=True)

    rows = [
        ["Từ viết tắt", "Tiếng Anh", "Tiếng Việt"],
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["CORS", "Cross-Origin Resource Sharing", "Chia sẻ tài nguyên khác nguồn"],
        ["CRUD", "Create – Read – Update – Delete", "Thêm – Đọc – Sửa – Xóa"],
        ["HSP", "Hybrid Session Pattern", "Mẫu phiên kết hợp"],
        ["JWT", "JSON Web Token", "Mã xác thực dạng JSON"],
        ["", " Clustering", "Thuật toán phân cụm K trung bình"],
        ["ML", "Machine Learning", "Học máy"],
        ["ORM", "Object-Relational Mapping", "Ánh xạ đối tượng – quan hệ"],
        ["RFM", "Recency – Frequency – Monetary", "Độ mới – Tần suất – Giá trị"],
        ["RIC", "Item-based Recommender with Forgetting Factor", "Gợi ý theo item có hệ số quên"],
        ["REST", "Representational State Transfer", "Kiến trúc truyền tải trạng thái"],
        ["UI/UX", "User Interface / User Experience", "Giao diện / Trải nghiệm người dùng"],
    ]
    add_table(doc, rows)


# --------------------------------------------------------------------------
def main():
    doc = new_document()
    add_cover(doc)
    add_front_matter(doc)

    files = sorted(glob.glob(os.path.join(SRC_DIR, "*.md")))
    if not files:
        raise SystemExit("Không tìm thấy file nguồn trong %s" % SRC_DIR)

    for path in files:
        with open(path, encoding="utf-8") as f:
            render_markdown(doc, f.read())

    doc.save(OUTPUT)
    print("Saved:", OUTPUT)


if __name__ == "__main__":
    main()
