# CHƯƠNG 1. GIỚI THIỆU

## 1.1. Tổng quan

Thương mại điện tử giúp người mua tiếp cận nhiều ngành hàng, so sánh sản phẩm và đặt hàng trực tuyến. Tuy nhiên, khi danh sách sản phẩm lớn, việc tìm được mặt hàng phù hợp có thể mất thời gian; người bán cũng cần công cụ để tiếp cận đúng nhóm khách hàng. Hệ thống gợi ý theo phiên là một hướng xử lý bài toán này: nghiên cứu trên thương mại điện tử đã khảo sát việc sử dụng thứ tự và đồng xuất hiện của sản phẩm để đề xuất nội dung cho người dùng đang duyệt ẩn danh [1].

Với góc nhìn đó, đề tài được xây dựng theo hướng một sàn thương mại điện tử đa người bán (marketplace), trong đó ba nhóm người dùng có vai trò và nhu cầu khác nhau cùng tồn tại trên một hệ thống:

- **Quản trị viên (Admin)** quản lý danh mục, người dùng, phê duyệt đối tác, cấu hình hệ thống, theo dõi hoạt động của sàn và điều khiển các mô hình gợi ý.
- **Đối tác kinh doanh (Partner)** sở hữu gian hàng riêng, tự đăng bán sản phẩm và tự xử lý đơn hàng phát sinh từ gian hàng của mình.
- **Khách hàng (Customer)** tìm kiếm, mua sắm, đánh giá sản phẩm và nhận các gợi ý cá nhân hóa.

Điểm khác biệt của hệ thống so với một website bán hàng thông thường nằm ở **động cơ gợi ý (Recommendation Engine)** được triển khai như một dịch vụ độc lập. Động cơ này gồm hai mô hình bổ trợ cho nhau. Mô hình thứ nhất là **phân cụm khách hàng** dựa trên chỉ số RFM (Recency – Frequency – Monetary) kết hợp thuật toán **K-Means**, cho biết mỗi khách hàng thuộc nhóm nào và nhóm đó quan tâm đến những sản phẩm gì. Mô hình thứ hai là **gợi ý theo phiên (Session-based Recommendation)**, phân tích chuỗi hành vi xem sản phẩm trong một phiên truy cập để dự đoán sản phẩm tiếp theo mà khách hàng có khả năng quan tâm. Hai mô hình này trả lời hai câu hỏi khác nhau: “Khách hàng này là ai?” và “Ngay lúc này khách hàng đang muốn gì?”.

Toàn bộ hệ thống được đóng gói bằng Docker Compose, gồm năm dịch vụ: cơ sở dữ liệu PostgreSQL, bộ đệm Redis, máy chủ API Node.js, dịch vụ ML viết bằng Python/FastAPI và ứng dụng web React. Cách tổ chức này cho phép dịch vụ ML được huấn luyện lại hoặc thay thế mô hình mà không ảnh hưởng đến phần bán hàng, đồng thời giữ cho mã nguồn nghiệp vụ và mã nguồn học máy tách biệt rõ ràng.

## 1.2. Mục tiêu của đề tài

### 1.2.1. Mục tiêu tổng quát

Xây dựng một hệ thống thương mại điện tử hoàn chỉnh cho ba nhóm người dùng, tích hợp động cơ gợi ý sản phẩm dựa trên phân cụm khách hàng và hành vi theo phiên, có khả năng triển khai thực tế bằng Docker và dễ dàng mở rộng.

### 1.2.2. Mục tiêu cụ thể

- Khảo sát nhu cầu của người mua, người bán và quản trị viên để xác định phạm vi chức năng phù hợp.
- Thiết kế kiến trúc hệ thống theo hướng dịch vụ độc lập, tách biệt phần web, phần nghiệp vụ và phần học máy.
- Xây dựng đầy đủ nghiệp vụ cốt lõi của một sàn thương mại điện tử: xác thực, sản phẩm, giỏ hàng, đơn hàng, thanh toán, mã giảm giá, đánh giá, hoàn tiền, khiếu nại, chat và thông báo.
- Cài đặt mô hình phân cụm khách hàng bằng RFM và K-Means, tự chọn số cụm theo chỉ số silhouette.
- Cài đặt mô hình gợi ý theo phiên với nhiều chiến lược: ma trận đồng xuất hiện, dự đoán chuỗi, HSP, RIC và RIC-CIL.
- Tích hợp hai mô hình vào giao diện quản trị để chạy huấn luyện, xem kết quả và kiểm tra tự động.
- Đánh giá hệ thống thông qua bộ kịch bản kiểm thử chức năng và kiểm thử dịch vụ ML.

## 1.3. Phạm vi đề tài

### 1.3.1. Phạm vi thực hiện

- Xây dựng ứng dụng web cho cả ba nhóm người dùng, chạy trên trình duyệt máy tính và có giao diện co giãn theo kích thước màn hình.
- Xây dựng máy chủ API RESTful, xác thực bằng JWT kết hợp đăng nhập Google OAuth 2.0.
- Lưu trữ dữ liệu trên PostgreSQL thông qua Prisma ORM, sử dụng Redis để đệm dữ liệu ít thay đổi.
- Triển khai dịch vụ ML riêng bằng Python/FastAPI, giao tiếp với máy chủ API qua HTTP.
- Đóng gói toàn bộ hệ thống bằng Docker Compose và cung cấp dữ liệu mẫu để chạy thử.
- Tích hợp API tạo yêu cầu thanh toán và xử lý callback/IPN cho VNPay, MoMo; việc giao dịch thực tế phụ thuộc cấu hình tài khoản và môi trường do cổng thanh toán cung cấp.

### 1.3.2. Ngoài phạm vi đề tài

- Không triển khai ứng dụng di động native; giao diện web được thiết kế responsive thay thế.
- Không xử lý giao vận thực tế, không tích hợp đơn vị vận chuyển thứ ba.
- Không xử lý dữ liệu cá nhân ở quy mô lớn, không huấn luyện mô hình học sâu do giới hạn dữ liệu và tài nguyên.
- Không bao gồm hạ tầng triển khai đám mây, cân bằng tải hay tự động mở rộng quy mô.

## 1.4. Phương pháp thực hiện

### 1.4.1. Phương pháp khảo sát và thu thập yêu cầu

Nhóm kết hợp ba hướng khảo sát:

- **Nghiên cứu tài liệu:** đọc đặc tả các sàn thương mại điện tử lớn, tài liệu về hệ thống gợi ý, các bài báo về gợi ý theo phiên (HSP, RIC) và tài liệu về phân cụm RFM – K-Means.
- **Quan sát và trải nghiệm thực tế:** trực tiếp sử dụng các sàn phổ biến để ghi nhận luồng nghiệp vụ, cách hiển thị gợi ý và các điểm bất tiện của người bán nhỏ.
- **Phỏng vấn nhanh:** trao đổi với một số người mua quen mua sắm trực tuyến và người bán nhỏ để xác định các chức năng bắt buộc phải có.

### 1.4.2. Xây dựng hệ thống và kiến trúc

Đề tài áp dụng quy trình phát triển lặp (theo tinh thần Agile) và kiến trúc hướng dịch vụ:

- **Máy chủ API (Node.js, Express.js, Prisma):** xử lý toàn bộ nghiệp vụ, phân quyền theo vai trò, đệm dữ liệu bằng Redis.
- **Ứng dụng web (React, Vite, Redux Toolkit, Tailwind CSS):** tách route theo ba nhánh người dùng, tải lười để giảm dung lượng tải trang.
- **Dịch vụ ML (Python, FastAPI, scikit-learn):** huấn luyện và suy luận cho hai mô hình gợi ý.
- **Cơ sở dữ liệu và bộ đệm (PostgreSQL, Redis):** lưu trữ lâu dài và tăng tốc truy vấn.
- **Triển khai (Docker Compose):** năm dịch vụ chạy chung một mạng nội bộ, chỉ mở các cổng cần thiết.

### 1.4.3. Chức năng đặc biệt

Điểm nhấn của đề tài là **cá nhân hóa hai lớp**. Lớp thứ nhất dựa trên chân dung khách hàng do phân cụm tạo ra, phù hợp cho gợi ý dài hạn như “sản phẩm nên xem hôm nay”. Lớp thứ hai dựa trên hành vi trong phiên hiện tại, phù hợp cho gợi ý tức thời như “sản phẩm nên xem tiếp theo”. Hệ thống còn có cơ chế **tự động huấn luyện lại** mô hình phiên khi phát hiện dữ liệu mới, giúp gợi ý không bị “cũ” theo thời gian mà không cần thao tác thủ công của quản trị viên.

## 1.5. Ý nghĩa khoa học và thực tiễn

### 1.5.1. Ý nghĩa khoa học

- Vận dụng có hệ thống hai họ phương pháp gợi ý khác nhau (phân cụm dựa trên giá trị khách hàng và gợi ý dựa trên chuỗi hành vi) trong cùng một hệ thống, cho thấy cách hai mô hình bổ trợ thay vì thay thế nhau.
- Trình bày quy trình biến dữ liệu hành vi thô (lượt xem sản phẩm, đơn hàng) thành dữ liệu huấn luyện cho mô hình gợi ý theo phiên.
- Đề xuất cách tổ chức dịch vụ học máy độc lập trong kiến trúc hướng dịch vụ, tách vòng đời huấn luyện mô hình khỏi vòng đời phát hành phần mềm.

### 1.5.2. Ý nghĩa thực tiễn

- **Với người mua:** giảm thời gian tìm kiếm, tăng khả năng tìm thấy sản phẩm phù hợp.
- **Với người bán nhỏ:** có gian hàng riêng, tự chủ động xử lý đơn và tiếp cận khách hàng mà không cần đầu tư hạ tầng.
- **Với quản trị viên:** có công cụ theo dõi hoạt động sàn, phê duyệt đối tác và điều khiển mô hình gợi ý ngay trên giao diện.
- **Với mục tiêu học tập:** là sản phẩm tổng hợp kiến thức về phát triển web, cơ sở dữ liệu, bảo mật, triển khai container và học máy ứng dụng.

## 1.6. Cấu trúc quyển báo cáo

Nội dung quyển báo cáo được trình bày trong bảy chương:

- **Chương 1 – Giới thiệu:** tổng quan, mục tiêu, phạm vi, phương pháp, ý nghĩa và cấu trúc báo cáo.
- **Chương 2 – Cơ sở lý thuyết và công nghệ liên quan:** kiến trúc hướng dịch vụ, các công nghệ sử dụng và lý thuyết về hệ thống gợi ý.
- **Chương 3 – Phân tích yêu cầu và thiết kế hệ thống:** khảo sát, đặc tả yêu cầu, thiết kế kiến trúc, cơ sở dữ liệu, API và mô hình gợi ý.
- **Chương 4 – Cài đặt và triển khai hệ thống:** môi trường phát triển, các module chính, tích hợp ML và đóng gói Docker.
- **Chương 5 – Kiểm thử và đánh giá hệ thống:** kịch bản kiểm thử, kết quả kiểm thử dịch vụ ML và đánh giá chung.
- **Chương 6 – Kế hoạch khởi nghiệp:** phân tích thị trường, mô hình kinh doanh, kế hoạch nhân sự và chi phí.
- **Chương 7 – Kết luận và hướng phát triển:** kết quả đạt được, hạn chế và định hướng mở rộng.

