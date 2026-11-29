# CHƯƠNG 3. PHÂN TÍCH YÊU CẦU VÀ THIẾT KẾ HỆ THỐNG

## 3.1. Khảo sát và thu thập yêu cầu

### 3.1.1. Phương pháp thực hiện

Nhóm kết hợp hai phương pháp nhằm bảo đảm yêu cầu vừa sát thực tế vừa có cơ sở lý thuyết:

- **Nghiên cứu tài liệu:** phân tích đặc tả và luồng nghiệp vụ của các sàn thương mại điện tử đa người bán, tài liệu về hệ thống gợi ý, các bài báo về gợi ý theo phiên và phương pháp phân khúc RFM.
- **Quan sát và trải nghiệm thực tế:** trực tiếp sử dụng các sàn phổ biến ở Việt Nam để ghi nhận cách trình bày sản phẩm, luồng đặt hàng, cách hiển thị gợi ý và những khó khăn của người bán nhỏ khi tham gia sàn.

### 3.1.2. Kế hoạch khảo sát

| Kế hoạch | Mục đích | Đối tượng | Cách thực hiện |
|---|---|---|---|
| Khảo sát ứng dụng tương tự | Xác định chức năng chuẩn và khoảng trống | Các sàn thương mại điện tử phổ biến | Đóng vai người mua, người bán; ghi lại luồng nghiệp vụ |
| Phỏng vấn nhanh người dùng | Xác định nhu cầu thực tế | 10 người mua quen mua trực tuyến, 3 người bán nhỏ | Hỏi về khó khăn khi tìm sản phẩm và khi quản lý đơn |

### 3.1.3. Kết quả thu thập và phân tích

Từ khảo sát, nhóm rút ra các nhận định chính:

- Người mua bỏ cuộc khi phải duyệt quá nhiều trang sản phẩm; nhu cầu gợi ý đúng xuất hiện ngay ở trang chủ và trang chi tiết sản phẩm.
- Người bán nhỏ cần tự chủ đơn hàng của mình, không muốn phụ thuộc vào quản trị viên để đổi trạng thái đơn.
- Quản trị viên cần công cụ phê duyệt đối tác và theo dõi hoạt động, nhưng không nên can thiệp vào từng đơn hàng.
- Khách vãng lai chiếm tỷ lệ lớn, nên gợi ý không được phụ thuộc vào việc đăng nhập.

## 3.2. Đặc tả yêu cầu chức năng

### 3.2.1. Yêu cầu chức năng dành cho khách hàng

| Mã | Chức năng | Mô tả |
|---|---|---|
| KH-01 | Đăng ký, đăng nhập | Đăng ký bằng email/mật khẩu, đăng nhập, đăng nhập Google OAuth 2.0 |
| KH-02 | Duyệt sản phẩm | Xem danh sách theo danh mục, lọc theo giá, đánh giá, tìm kiếm, phân trang |
| KH-03 | Chi tiết sản phẩm | Xem mô tả, biến thể, đánh giá, sản phẩm tương tự |
| KH-04 | Giỏ hàng | Thêm, sửa số lượng, xóa, xóa toàn bộ |
| KH-05 | Đặt hàng | Tạo đơn từ giỏ, chọn địa chỉ, phương thức thanh toán, áp mã giảm giá |
| KH-06 | Theo dõi đơn | Xem trạng thái đơn, hủy khi còn chờ xử lý, xác nhận đã nhận hàng, mua lại |
| KH-07 | Đánh giá | Tạo đánh giá cho sản phẩm đã mua, xem phản hồi của người bán |
| KH-08 | Kho voucher | Xem và lưu mã giảm giá, sao chép mã, lọc theo loại |
| KH-09 | Theo dõi shop | Theo dõi và bỏ theo dõi cửa hàng |
| KH-10 | Chat với shop | Nhắn tin trực tiếp qua widget nổi |
| KH-11 | Địa chỉ giao hàng | Thêm, sửa, xóa nhiều địa chỉ |
| KH-12 | Hoàn tiền, khiếu nại | Gửi yêu cầu hoàn tiền, báo cáo vi phạm |
| KH-13 | Gợi ý cá nhân hóa | Nhận gợi ý theo nhóm khách hàng và theo phiên đang xem |

### 3.2.2. Yêu cầu chức năng dành cho đối tác kinh doanh

| Mã | Chức năng | Mô tả |
|---|---|---|
| DT-01 | Đăng ký đối tác | Cung cấp tên shop, mô tả, mã số thuế, địa chỉ kinh doanh |
| DT-02 | Quản lý sản phẩm | Thêm, sửa, xóa sản phẩm thuộc shop mình |
| DT-03 | Quản lý đơn hàng | Xem đơn có sản phẩm của shop, cập nhật trạng thái giao hàng |
| DT-04 | Dashboard | Thống kê sản phẩm, đơn hàng, doanh thu theo tháng |
| DT-05 | Quản lý đánh giá | Xem và phản hồi đánh giá của khách |
| DT-06 | Mã giảm giá riêng | Tạo và quản lý mã giảm giá cho shop |
| DT-07 | Chat với khách | Trả lời tin nhắn của khách hàng |
| DT-08 | Cập nhật hồ sơ shop | Sửa thông tin cửa hàng |

### 3.2.3. Yêu cầu chức năng dành cho quản trị viên

| Mã | Chức năng | Mô tả |
|---|---|---|
| QT-01 | Dashboard hệ thống | Thống kê người dùng, sản phẩm, đối tác, danh mục |
| QT-02 | Quản lý danh mục | Thêm, sửa, xóa danh mục sản phẩm |
| QT-03 | Quản lý người dùng | Xem, sửa, phân quyền, vô hiệu hóa tài khoản |
| QT-04 | Phê duyệt đối tác | Duyệt hoặc từ chối đối tác đăng ký mới |
| QT-05 | Phân cụm khách hàng | Chạy phân cụm K-Means, xem profile và thống kê cụm |
| QT-06 | Kiểm tra ML | Chạy tự động chuỗi kiểm tra dịch vụ ML và xem kết quả từng bước |
| QT-07 | Mã giảm giá, banner, flash sale | Quản lý khuyến mãi toàn sàn |
| QT-08 | Hoàn tiền, vi phạm | Xử lý yêu cầu hoàn tiền và báo cáo vi phạm |
| QT-09 | Audit log | Xem lịch sử hành động quan trọng |
| QT-10 | Cài đặt hệ thống | Cấu hình tên site, phí vận chuyển, tham số phân cụm |

### 3.2.4. Yêu cầu phi chức năng

| Nhóm | Yêu cầu |
|---|---|
| Hiệu năng | Trang danh sách phản hồi dưới 1 giây với dữ liệu mẫu; dữ liệu đọc nhiều được đệm bằng Redis |
| Bảo mật | Mật khẩu băm bcrypt; JWT có hạn; phân quyền theo vai trò ở tầng middleware; chặn tấn công cơ bản bằng Helmet, CORS, rate limit |
| Khả dụng | Giao diện responsive, có trạng thái tải và thông báo lỗi rõ ràng |
| Mở rộng | Dịch vụ ML tách riêng, có thể thay mô hình hoặc nhân bản độc lập |
| Triển khai | Chạy được bằng một lệnh `docker-compose up` trên máy có Docker |
| Dữ liệu | Có dữ liệu mẫu để chạy thử toàn bộ luồng và huấn luyện mô hình |

### 3.2.5. Yêu cầu liên quan đến AI

| Mã | Yêu cầu |
|---|---|
| AI-01 | Phân cụm khách hàng dựa trên RFM, số cụm chọn theo silhouette score |
| AI-02 | Gợi ý sản phẩm theo nhóm khách hàng đã phân cụm |
| AI-03 | Gợi ý theo phiên hỗ trợ tối thiểu 7 chiến lược: hybrid, cooccurrence, sequence, hsp, ric, ric_cil, popularity |
| AI-04 | Tham số `top_n`, `alpha`, `exclude_session_items` điều chỉnh được qua API |
| AI-05 | Tự động huấn luyện lại mô hình phiên khi có dữ liệu mới, có giới hạn tần suất |
| AI-06 | Trả kết quả trong thời gian chấp nhận được (dưới 1 giây với dữ liệu mẫu) |

## 3.3. Các chức năng chính của hệ thống

Hệ thống được tổ chức thành các nhóm chức năng:

- **Nhóm xác thực và tài khoản:** đăng ký, đăng nhập, làm mới token, đăng xuất, đăng nhập Google, cập nhật hồ sơ, đổi ảnh đại diện.
- **Nhóm bán hàng:** danh mục, sản phẩm, biến thể, banner, flash sale, mã giảm giá.
- **Nhóm mua hàng:** giỏ hàng, đặt hàng, tạo yêu cầu thanh toán VNPay/MoMo, tiếp nhận callback/IPN, theo dõi đơn, mua lại và gửi yêu cầu hoàn tiền. Giao dịch thật cần cấu hình tài khoản cổng thanh toán.
- **Nhóm tương tác:** đánh giá, phản hồi đánh giá, chat khách – shop, theo dõi shop, thông báo.
- **Nhóm quản trị:** người dùng, đối tác, cài đặt, audit log, vi phạm.
- **Nhóm gợi ý:** phân cụm khách hàng, gợi ý theo cụm, gợi ý theo phiên, sản phẩm thịnh hành, sản phẩm tương tự.

## 3.4. Thiết kế kiến trúc hệ thống

### 3.4.1. Kiến trúc tổng thể

Hệ thống gồm năm dịch vụ độc lập, giao tiếp qua mạng nội bộ của Docker Compose:

| Dịch vụ | Công nghệ | Cổng | Vai trò |
|---|---|---|---|
| `frontend` | React, Vite, Tailwind | 3000 | Giao diện web cho ba nhóm người dùng |
| `backend` | Node.js, Express, Prisma | 5000 | API nghiệp vụ, xác thực, phân quyền, đệm |
| `ml-service` | Python, FastAPI, scikit-learn | 8000 | Huấn luyện và suy luận mô hình gợi ý |
| `postgres` | PostgreSQL 15 | 5432 | Lưu trữ dữ liệu lâu dài |
| `redis` | Redis 7 | 6379 | Đệm dữ liệu đọc nhiều |

Luồng xử lý một yêu cầu điển hình:

1. Trình duyệt gọi API của máy chủ (qua proxy của Vite khi phát triển).
2. Middleware xác thực kiểm tra JWT và vai trò người dùng.
3. Controller xử lý nghiệp vụ, đọc/ghi PostgreSQL qua Prisma, kiểm tra đệm Redis trước khi truy vấn.
4. Nếu yêu cầu liên quan đến gợi ý, máy chủ gọi dịch vụ ML qua HTTP với thời gian chờ 60 giây.
5. Dịch vụ ML trả danh sách sản phẩm kèm điểm số; máy chủ chuẩn hóa và trả về cho trình duyệt.

### 3.4.2. Lý do tách dịch vụ ML

- Mã học máy dùng Python, không phù hợp để chạy chung tiến trình Node.js.
- Huấn luyện mô hình tốn CPU và có thể chặn tiến trình; tách riêng giúp API bán hàng không bị chậm.
- Có thể thay đổi thuật toán, huấn luyện lại hoặc nhân bản dịch vụ ML mà không phát hành lại máy chủ API.

### 3.4.3. Nguyên tắc thiết kế

- Mỗi dịch vụ sở hữu dữ liệu của mình; máy chủ API là nơi duy nhất truy cập cơ sở dữ liệu.
- Dịch vụ ML không kết nối trực tiếp cơ sở dữ liệu mà nhận dữ liệu qua yêu cầu HTTP, nhờ đó không phụ thuộc lược đồ dữ liệu.
- Mọi thao tác quan trọng đều ghi audit log để truy vết.
- Các tham số cấu hình đặt trong biến môi trường, không viết cứng trong mã nguồn.
