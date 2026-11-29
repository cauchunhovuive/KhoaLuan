# CHƯƠNG 6. THỊ TRƯỜNG, MÔ HÌNH DOANH THU VÀ KẾ HOẠCH KHỞI NGHIỆP

## 6.1. Phân tích thị trường mục tiêu

KhoaLuan được định hướng là sàn thương mại điện tử đa ngành, kết nối người mua với các cửa hàng trực tuyến. Phạm vi sản phẩm mẫu hiện có gồm điện tử, thời trang, gia dụng, sách, mỹ phẩm, thể thao, thú cưng, nội thất và mẹ bé. Hệ thống phục vụ hai nhóm người dùng chính: khách hàng mua sắm trực tuyến và đối tác kinh doanh cần công cụ quản lý gian hàng.

- **Khách hàng:** người dùng muốn tìm kiếm, so sánh và mua sản phẩm trên một nền tảng; các tính năng gợi ý giúp họ khám phá sản phẩm theo hành vi xem và lịch sử mua hàng.
- **Đối tác kinh doanh:** cửa hàng nhỏ và vừa muốn đăng bán sản phẩm, theo dõi đơn hàng, quản lý khuyến mãi và xem số liệu hoạt động của gian hàng.

Sàn thương mại điện tử có nhiều lựa chọn sản phẩm, nhưng người mua vẫn cần công cụ giúp thu hẹp danh sách phù hợp; người bán cũng cần cách tiếp cận khách hàng và quản lý hoạt động bán hàng tập trung. KhoaLuan tập trung vào các cơ hội sau:

- Cung cấp quy trình mua sắm liền mạch từ duyệt sản phẩm, giỏ hàng đến đặt và theo dõi đơn.
- Giúp đối tác tự quản lý sản phẩm, đơn hàng, đánh giá và mã giảm giá trong phạm vi cửa hàng của mình.
- Cá nhân hóa việc khám phá sản phẩm bằng phân cụm khách hàng RFM–K-Means và gợi ý theo phiên.

## 6.2. Mô hình doanh thu

Các nguồn doanh thu dưới đây là phương án kinh doanh đề xuất cho giai đoạn phát triển; hệ thống hiện tại tập trung xây dựng và trình diễn các nghiệp vụ cốt lõi, chưa ghi nhận doanh thu thương mại thực tế.

| Nguồn | Cách tạo | Giai đoạn áp dụng |
|---|---|---|
| Phí giao dịch | Thu một tỷ lệ thỏa thuận trên đơn hàng hoàn tất | Khi có đối tác và giao dịch thực |
| Gói dịch vụ cửa hàng | Cung cấp gói miễn phí cơ bản và gói trả phí có báo cáo, công cụ quản lý nâng cao | Sau giai đoạn thử nghiệm |
| Quảng bá sản phẩm | Cung cấp vị trí hiển thị nổi bật cho sản phẩm hoặc gian hàng | Khi lưu lượng truy cập đủ ổn định |

Việc triển khai mô hình doanh thu cần dựa trên thỏa thuận minh bạch với đối tác, chi phí vận hành thực tế và mức độ sử dụng của khách hàng. Các khoản phí trong bảng là phương án đề xuất, không phải chức năng thanh toán phí đã triển khai trong phiên bản hiện tại.

## 6.3. Kế hoạch khởi nghiệp

### 6.3.1. Giai đoạn thử nghiệm (0–3 tháng)
- Mời một nhóm cửa hàng ở nhiều ngành hàng tham gia dùng thử nền tảng.
- Kiểm tra các luồng đăng ký, duyệt đối tác, quản lý sản phẩm, đặt hàng và xử lý đơn.
- Thu thập phản hồi về khả năng tìm kiếm, chất lượng gợi ý và thao tác quản lý gian hàng.
- Theo dõi lỗi hệ thống, thời gian phản hồi và chi phí vận hành môi trường triển khai.

### 6.3.2. Giai đoạn hoàn thiện (3–6 tháng)
- Hoàn thiện quy trình hỗ trợ cửa hàng và hướng dẫn sử dụng cho đối tác.
- Bổ sung báo cáo theo nhu cầu thực tế của người bán và cải thiện các bộ lọc sản phẩm.
- Đánh giá chất lượng gợi ý trên dữ liệu đủ lớn hơn, đồng thời theo dõi các chỉ số như lượt nhấp và chuyển đổi.
- Rà soát bảo mật, sao lưu dữ liệu và khả năng xử lý lỗi trước khi mở rộng người dùng.

### 6.3.3. Giai đoạn mở rộng (6–12 tháng)
- Mở rộng số lượng cửa hàng và ngành hàng sau khi quy trình thử nghiệm ổn định.
- Hoàn thiện tích hợp thanh toán VNPay/MoMo trên môi trường được cổng thanh toán cấp phép và kiểm thử; bổ sung quy trình đối soát giao dịch.
- Nghiên cứu tích hợp đơn vị vận chuyển khi có nhu cầu và điều kiện hợp tác phù hợp.
- Xem xét phát triển ứng dụng di động, chương trình khách hàng thân thiết và công cụ phân tích nâng cao.

### 6.3.4. Bảng dự toán tài chính (kịch bản minh họa trong 6 tháng đầu)

| Tháng | Doanh thu dự kiến (triệu đồng) | Chi phí dự kiến (triệu đồng) | Chênh lệch (triệu đồng) |
|---|---:|---:|---:|
| 1 | 0 | 20 | -20 |
| 2 | 0 | 22 | -22 |
| 3 | 3 | 25 | -22 |
| 4 | 8 | 30 | -22 |
| 5 | 15 | 35 | -20 |
| 6 | 25 | 40 | -15 |

Bảng trên chỉ là kịch bản lập kế hoạch, không phải số liệu kinh doanh đã phát sinh. Khi triển khai thực tế cần thay các giá trị giả định bằng báo giá hạ tầng, chi phí nhân sự, thỏa thuận với đối tác và số liệu giao dịch thu thập được.

## 6.4. Nhân sự và phân công

| Vai trò | Số người dự kiến | Trách nhiệm chính |
|---|---:|---|
| Quản lý sản phẩm | 1 | Thu thập yêu cầu, lập kế hoạch phát triển và phối hợp với đối tác |
| Lập trình viên backend | 1 | Phát triển API, cơ sở dữ liệu, xác thực và tích hợp thanh toán |
| Lập trình viên frontend | 1 | Phát triển giao diện khách hàng, đối tác và quản trị viên |
| Kỹ sư dữ liệu/ML | 1 | Theo dõi dữ liệu, huấn luyện và đánh giá mô hình gợi ý |
| Hỗ trợ đối tác | 1 | Hướng dẫn cửa hàng, tiếp nhận phản hồi và hỗ trợ vận hành |
| Tổng cộng | 5 người | Nhân sự dự kiến khi mở rộng, không phải quy mô nhóm thực hiện khóa luận |

## 6.5. Kết luận chương

Kế hoạch phát triển KhoaLuan dựa trên nền tảng thương mại điện tử đa ngành đã có các chức năng cho khách hàng, đối tác và quản trị viên, cùng hai hướng cá nhân hóa sản phẩm. Các bước tiếp theo là thử nghiệm với cửa hàng và người mua, đo lường hiệu quả bằng dữ liệu thực tế, hoàn thiện vận hành và chỉ mở rộng mô hình doanh thu khi có đủ căn cứ. Chương tiếp theo tổng kết kết quả, hạn chế và hướng phát triển của hệ thống.
