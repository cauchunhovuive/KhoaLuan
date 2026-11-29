from pathlib import Path
from math import atan2, cos, sin
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path(__file__).resolve().parent.parent
FONT = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 22)
BOLD = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 24)
INK = "#172235"


def diagram(name, lanes, nodes, edges):
    image = Image.new("RGB", (1200, 960), "white")
    draw = ImageDraw.Draw(image)
    width = 1160 // len(lanes)
    for i, lane in enumerate(lanes):
        x = 20 + i * width
        draw.rectangle((x, 20, x + width, 940), outline=INK, width=2)
        draw.rectangle((x, 20, x + width, 66), fill="#e8eef6", outline=INK, width=2)
        draw.text((x + width // 2, 43), lane, font=BOLD, fill=INK, anchor="mm")
    for points, label in edges:
        draw.line(points, fill=INK, width=2)
        x, y = points[-1]
        a, b = points[-2]
        angle = atan2(y - b, x - a)
        draw.polygon([(x, y), *[(x - 11*cos(angle+d), y - 11*sin(angle+d)) for d in (-.5, .5)]], fill=INK)
        if label:
            lx, ly, value = label
            bounds = draw.textbbox((lx, ly), value, font=FONT, anchor="mm")
            draw.rectangle(bounds, fill="white")
            draw.text((lx, ly), value, font=FONT, fill=INK, anchor="mm")
    for x, y, w, h, value in nodes:
        if value in ("start", "end"):
            if value == "end":
                draw.ellipse((x-13, y-13, x+13, y+13), outline=INK, width=2, fill="white")
            draw.ellipse((x-8, y-8, x+8, y+8), fill=INK)
            continue
        box = (x-w//2, y-h//2, x+w//2, y+h//2)
        if value.startswith("?"):
            draw.polygon([(x, box[1]), (box[2], y), (x, box[3]), (box[0], y)], fill="white", outline=INK, width=2)
            value = value[1:]
        else:
            draw.rounded_rectangle(box, radius=13, fill="white", outline=INK, width=2)
        draw.multiline_text((x, y), value, font=FONT, fill=INK, anchor="mm", align="center", spacing=3)
    path = ROOT / name
    image.save(path)
    return path


def edge(*points, label=None):
    return points, label


google = diagram("UC001_Dang_nhap_Google.png", ["Người dùng", "KhoaLuan", "Google"], [
    (213, 95, 0, 0, "start"), (213, 145, 280, 54, "Nhấn nút Google"),
    (600, 145, 310, 66, "Chuyển trình duyệt\nsang Google OAuth"),
    (985, 145, 300, 66, "Hiển thị màn hình\nxác thực và cấp quyền"),
    (213, 250, 290, 66, "Chọn tài khoản\nvà tiếp tục"),
    (985, 250, 300, 66, "Trả kết quả OAuth\nvề backend"),
    (600, 349, 310, 66, "Passport xử lý callback\nvà đọc hồ sơ Google"),
    (600, 445, 270, 76, "?Callback\nthành công?"),
    (213, 445, 300, 66, "Quay về trang đăng nhập\nvới tham số lỗi"),
    (213, 507, 0, 0, "end"),
    (600, 560, 330, 72, "Tìm tài khoản theo Google ID\nhoặc email Google"),
    (600, 669, 330, 88, "Dùng tài khoản tìm thấy,\nliên kết tài khoản email\nhoặc tạo khách hàng mới"),
    (600, 774, 330, 72, "Tạo token và chuyển về\ntrang callback của web"),
    (600, 867, 340, 76, "Lưu token, gọi lấy hồ sơ,\nhiện thành công và về trang chủ"),
    (600, 925, 0, 0, "end"),
], [
    edge((213,103),(213,118)), edge((353,145),(445,145)), edge((755,145),(835,145)),
    edge((985,178),(985,196),(213,196),(213,217)),
    edge((358,250),(835,250)), edge((985,283),(985,349),(755,349)),
    edge((600,382),(600,407)), edge((465,445),(363,445),label=(414,427,"Không")),
    edge((213,478),(213,494)), edge((600,483),(600,524),label=(628,503,"Có")),
    edge((600,596),(600,625)), edge((600,713),(600,738)),
    edge((600,810),(600,829)), edge((600,905),(600,912)),
])

local = diagram("UC001_Dang_nhap_Email.png", ["Người dùng", "Hệ thống KhoaLuan"], [
    (310, 95, 0, 0, "start"),
    (310, 155, 335, 72, "Nhập email, mật khẩu\nvà nhấn Đăng nhập"),
    (885, 155, 430, 72, "Kiểm tra email và phương thức\nđăng nhập đã đăng ký"),
    (885, 258, 290, 80, "?Kết quả\nkiểm tra?"),
    (310, 360, 335, 68, "Thấy biểu mẫu đăng ký\nkhi email chưa tồn tại"),
    (310, 465, 335, 68, "Nhận yêu cầu dùng Google\nkhi tài khoản dùng Google"),
    (885, 450, 420, 76, "Kiểm tra trạng thái tài khoản\nvà đối chiếu mật khẩu"),
    (885, 563, 290, 80, "?Xác thực\nthành công?"),
    (310, 563, 335, 68, "Nhận thông báo lỗi\nđăng nhập"),
    (310, 654, 0, 0, "end"),
    (885, 683, 430, 72, "Tạo token, lưu refresh token\nvà trả thông tin người dùng"),
    (885, 803, 430, 82, "Lưu token, cập nhật trạng thái,\nhiện thành công và về trang chủ"),
    (885, 887, 0, 0, "end"),
], [
    edge((310,103),(310,119)), edge((477,155),(670,155)), edge((885,191),(885,218)),
    edge((740,258),(400,258),(400,326),label=(543,242,"Chưa có email")),
    edge((885,298),(885,400),(400,400),(400,431),label=(589,381,"Tài khoản Google")),
    edge((1030,258),(1121,258),(1121,450),(1095,450),label=(1084,235,"Email")),
    edge((885,488),(885,523)), edge((740,563),(477,563),label=(592,546,"Không")),
    edge((310,597),(310,641)), edge((142,360),(94,360),(94,654),(297,654)),
    edge((142,465),(94,465),(94,654),(297,654)), edge((885,603),(885,647),label=(913,624,"Có")),
    edge((885,719),(885,762)), edge((885,844),(885,874)),
])

doc = Document()
section = doc.sections[0]
section.page_width, section.page_height = Cm(21), Cm(29.7)
section.left_margin, section.right_margin = Cm(3), Cm(2)
section.top_margin = section.bottom_margin = Cm(2)
for style in ("Normal", "Heading 1", "Heading 2"):
    doc.styles[style].font.name = "Times New Roman"
    doc.styles[style].font.size = Pt(13)


def table(headers, rows):
    t = doc.add_table(rows=0, cols=len(headers))
    t.style = "Table Grid"
    for index, values in enumerate([headers, *rows]):
        cells = t.add_row().cells
        for cell, value in zip(cells, values):
            run = cell.paragraphs[0].add_run(value)
            run.bold = index == 0
        from docx.oxml import OxmlElement
        t.rows[-1]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


doc.add_heading("UC001 – Đăng nhập", 1)
table(("Mục", "Nội dung"), [
    ("Tên use case", "UC001_Đăng nhập"),
    ("Tác nhân", "Người dùng web KhoaLuan. Google tham gia khi người dùng chọn đăng nhập bằng Google."),
    ("Mô tả", "Người dùng có thể đăng nhập bằng Google hoặc bằng email và mật khẩu. Khi đăng nhập qua Google, KhoaLuan tìm tài khoản hiện có, liên kết tài khoản email trùng khớp hoặc tạo tài khoản khách hàng mới."),
    ("Điều kiện trước", "Người dùng đang ở màn hình đăng nhập. Với Google, người dùng có tài khoản Google và hệ thống đã cấu hình Google OAuth."),
    ("Điều kiện sau", "Khi thành công, web lưu access token và refresh token rồi chuyển về trang chủ (/)."),
])
doc.add_heading("Luồng sự kiện chính – Đăng nhập bằng Google", 2)
table(("Tác nhân", "Hệ thống KhoaLuan", "Hệ thống Google"), [
    ("1. Nhấn nút Google.", "", ""),
    ("", "2. Mở /api/auth/google. Backend chuyển trình duyệt sang Google OAuth và yêu cầu quyền profile, email.", ""),
    ("", "", "3. Hiển thị giao diện xác thực và cấp quyền."),
    ("4. Chọn tài khoản và tiếp tục theo màn hình Google.", "", ""),
    ("", "", "5. Chuyển trình duyệt về callback backend với kết quả OAuth."),
    ("", "6. Passport xử lý callback, lấy hồ sơ và tìm tài khoản theo Google ID hoặc email có phương thức Google.", ""),
    ("", "7. Nếu tìm thấy tài khoản, sử dụng tài khoản đó. Nếu còn thiếu Google ID, cập nhật Google ID và ảnh đại diện nếu có.", ""),
    ("", "8. Tạo access token và refresh token. Lưu refresh token ở backend và chuyển trình duyệt về callback trên web kèm hai token.", ""),
    ("", "9. Web lưu token vào localStorage, gọi lấy hồ sơ qua /api/auth/me, hiển thị thông báo thành công và chuyển về trang chủ (/).", ""),
])
doc.add_heading("Luồng thay thế và ngoại lệ", 2)
table(("Tác nhân", "Hệ thống KhoaLuan", "Hệ thống Google"), [
    ("", "7.1. Nếu chưa tìm thấy tài khoản Google, tra cứu theo email. Nếu có tài khoản local cùng email, gắn Google ID và chuyển phương thức sang Google. Nếu chưa có tài khoản phù hợp, tạo tài khoản CUSTOMER. Tiếp tục bước 8.", ""),
    ("A1. Tại bước 1, nhập email và mật khẩu, rồi nhấn Đăng nhập.", "A2. Gọi POST /api/auth/check-email để kiểm tra email và phương thức đăng nhập.", ""),
    ("", "A2.1. Nếu email chưa tồn tại, hiển thị thông báo và mở biểu mẫu đăng ký ngay trên trang.", ""),
    ("", "A2.2. Nếu tài khoản dùng Google, thông báo người dùng đăng nhập bằng Google.", ""),
    ("", "A3. Nếu email tồn tại và giao diện cho phép đăng nhập bằng mật khẩu, gọi POST /api/auth/login. Backend kiểm tra tài khoản, trạng thái hoạt động và mật khẩu.", ""),
    ("", "A4. Nếu hợp lệ, backend tạo hai token, lưu refresh token và trả thông tin người dùng. Web lưu token, cập nhật trạng thái đăng nhập, thông báo thành công và về trang chủ.", ""),
    ("", "E1. Ở bước 6, nếu hồ sơ thiếu email hoặc Passport trả lỗi hay không có dữ liệu, backend chuyển về /login?error=google_auth_failed.", ""),
    ("", "E2. Ở bước 8, nếu backend thiếu access token, chuyển về /login?error=auth_failed. Ở bước 9, nếu callback web nhận tham số lỗi hoặc thiếu access token, hiển thị trạng thái thất bại và chuyển về /login?error=google_auth_failed.", ""),
    ("", "E3. Ở bước A3, backend trả 401 nếu tài khoản bị vô hiệu hóa, mật khẩu sai, tài khoản không tồn tại hoặc không có mật khẩu local. Giao diện hiển thị thông báo lỗi đăng nhập.", ""),
])
for title, path in (("Sơ đồ hoạt động – Đăng nhập bằng Google", google), ("Sơ đồ hoạt động – Đăng nhập bằng email", local)):
    doc.add_page_break()
    doc.add_heading(title, 2)
    doc.add_picture(str(path), width=Cm(16))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.save(ROOT / "UC001_Dang_nhap.docx")
