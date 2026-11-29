# CHƯƠNG 5. KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG

## 5.1. Mục tiêu và phạm vi kiểm thử

Kiểm thử nhằm xác nhận ba nhóm yêu cầu:

- **Chức năng:** các luồng nghiệp vụ chính hoạt động đúng với ba vai trò người dùng.
- **Tích hợp:** máy chủ API gọi được dịch vụ ML và nhận kết quả hợp lệ.
- **Phi chức năng:** hệ thống chịu được thao tác đồng thời ở mức dữ liệu mẫu, bảo mật cơ bản được đảm bảo, giao diện hiển thị đúng trên nhiều kích thước màn hình.

Phạm vi kiểm thử giới hạn ở môi trường Docker Compose chạy trên một máy, với bộ dữ liệu mẫu của dự án.

## 5.2. Môi trường kiểm thử

| Thành phần | Cấu hình |
|---|---|
| Máy kiểm thử | Windows 11, CPU 8 nhân, RAM 16 GB |
| Trình duyệt | Chrome, Edge, Firefox phiên bản mới nhất |
| Môi trường chạy | Docker Compose, 5 dịch vụ |
| Dữ liệu | Bộ seed mặc định: 24 người dùng, hơn 100 sản phẩm, 51 đơn hàng, hàng trăm lượt xem sản phẩm |
| Công cụ | Kiểm thử thủ công trên giao diện, Postman cho API, script `test-ml-all.js` cho dịch vụ ML |

## 5.3. Kịch bản kiểm thử chức năng

| Mã | Kịch bản | Dữ liệu đầu vào | Kết quả mong đợi |
|---|---|---|---|
| TC-01 | Đăng ký khách hàng mới | Email chưa tồn tại, mật khẩu hợp lệ | Tạo tài khoản, trả về token |
| TC-02 | Đăng ký với email đã tồn tại | Email có trong hệ thống | Báo lỗi trùng email |
| TC-03 | Đăng nhập sai mật khẩu | Mật khẩu không đúng | Trả lỗi 401, không lộ thông tin tài khoản |
| TC-04 | Làm mới access token | Refresh token hợp lệ | Trả access token mới |
| TC-05 | Thêm sản phẩm vào giỏ | Sản phẩm còn hàng | Giỏ hàng cập nhật đúng số lượng |
| TC-06 | Đặt hàng có mã giảm giá | Giỏ hàng hợp lệ, mã còn hiệu lực | Tạo đơn, tổng tiền đã trừ giảm giá |
| TC-07 | Hủy đơn khi đang chờ | Đơn ở trạng thái PENDING | Đơn chuyển CANCELLED, hoàn tồn kho |
| TC-08 | Đối tác cập nhật trạng thái đơn | Đơn có sản phẩm của shop | Trạng thái chuyển đúng luồng |
| TC-09 | Đối tác sửa sản phẩm của shop khác | Mã sản phẩm không thuộc shop | Bị từ chối 403 |
| TC-10 | Khách đánh giá sản phẩm đã mua | Đơn đã giao | Đánh giá được lưu, điểm trung bình cập nhật |
| TC-11 | Admin duyệt đối tác | Đối tác đang chờ duyệt | Đối tác chuyển sang đã duyệt |
| TC-12 | Khách không phải admin chạy phân cụm | Gọi endpoint phân cụm | Bị từ chối 403 |
| TC-13 | Phân trang danh sách sản phẩm | Hơn 10 sản phẩm | Trả đúng 10 phần tử mỗi trang, tổng số đúng |
| TC-14 | Tìm kiếm, lọc sản phẩm | Từ khóa, khoảng giá | Kết quả khớp điều kiện |
| TC-15 | Chat khách – shop | Tin nhắn mới | Tin nhắn xuất hiện ở cả hai phía sau chu kỳ làm mới |

## 5.4. Kiểm thử dịch vụ ML

Dự án có script `test-ml-all.js` chạy tuần tự sáu bước qua máy chủ API, giúp kiểm tra nhanh toàn bộ đường đi từ Node sang Python:

| Bước | Nội dung | Kết quả mong đợi |
|---|---|---|
| 1 | `GET /api/ml/health` | Dịch vụ ML phản hồi trạng thái hoạt động |
| 2 | `POST /api/ml/session/train` | Mô hình phiên huấn luyện thành công, trả về số phiên và số sản phẩm |
| 3 | `POST /api/clusters/run` | Phân cụm hoàn tất, trả về số cụm và phân bố khách hàng |
| 4 | `GET /api/recommendations/trending` | Trả danh sách sản phẩm thịnh hành |
| 5 | `POST /api/ml/session/recommend` | Trả danh sách gợi ý theo phiên, có điểm số |
| 6 | `POST /api/ml/session/recommend` với `strategy = ric` | Trả danh sách gợi ý theo chiến lược RIC |

Ngoài ra, trang **Kiểm tra ML** trên giao diện quản trị hiển thị kết quả từng bước kèm thời gian phản hồi, giúp phát hiện nhanh dịch vụ nào gặp sự cố.

Các trường hợp biên đã được xử lý trong mã nguồn:

- Phiên rỗng hoặc chưa có lượt xem: trả về danh sách theo độ phổ biến thay vì lỗi.
- Sản phẩm chưa từng xuất hiện trong dữ liệu huấn luyện: bỏ qua và bổ sung từ danh sách phổ biến.
- Dịch vụ ML không phản hồi: backend trả danh sách rỗng kèm cảnh báo, giao diện vẫn hiển thị bình thường.
- `alpha` ngoài khoảng cho phép: bị chặn ở tầng kiểm tra dữ liệu.

## 5.5. Kiểm thử phi chức năng

| Nhóm | Cách kiểm tra | Nhận xét |
|---|---|---|
| Hiệu năng | Đo thời gian phản hồi các endpoint thường dùng với dữ liệu mẫu | Danh sách sản phẩm, gợi ý, phân cụm đều phản hồi trong khoảng dưới một giây; lần huấn luyện đầu tiên lâu hơn do phải dựng ma trận |
| Bảo mật | Gọi API không kèm token, kèm token sai vai trò | Bị chặn đúng tại middleware, trả mã 401/403 |
| Tải đồng thời | Nhiều tab cùng mở trang chi tiết sản phẩm | Không phát sinh lỗi nhờ đệm Redis và cơ chế giới hạn tần suất |
| Giao diện | Kiểm tra trên màn hình 1366×768, 1920×1080 và chế độ thu nhỏ trình duyệt | Bố cục co giãn, không tràn ngang; bảng quản trị có thanh cuộn ngang khi cần |
| Triển khai | Chạy lại `docker-compose up` trên máy sạch | Hệ thống khởi động và seed dữ liệu thành công |

## 5.6. Đánh giá kết quả

**Ưu điểm**

- Ba nhánh người dùng hoạt động độc lập, phân quyền rõ ràng ở cả giao diện và API.
- Động cơ gợi ý được tách thành dịch vụ riêng, dễ thay thế và dễ mở rộng thuật toán.
- Cơ chế tự động huấn luyện lại giúp gợi ý theo phiên không bị lệch khi dữ liệu tích lũy.
- Hệ thống chạy được bằng một lệnh Docker, có dữ liệu mẫu đầy đủ để đánh giá.

**Hạn chế**

- Chưa có bộ dữ liệu lớn để đánh giá định lượng chất lượng gợi ý bằng các chỉ số như precision, recall hay NDCG; đánh giá hiện tại chủ yếu dựa trên tính đúng đắn của luồng nghiệp vụ.
- Mô hình gợi ý theo phiên dựa trên thống kê đếm, chưa dùng mô hình học sâu nên khó nắm được ngữ nghĩa sản phẩm.
- Backend đã có luồng tạo yêu cầu thanh toán VNPay/MoMo và xử lý callback/IPN; giao dịch trên cổng phụ thuộc cấu hình tài khoản và môi trường sandbox. Hoàn tiền chưa tự động gửi lệnh qua cổng thanh toán.
- Chưa có cơ chế sao lưu, giám sát và cảnh báo khi triển khai thực tế.

Nhìn chung, hệ thống đáp ứng các mục tiêu đã đặt ra ở Chương 1: có đủ nghiệp vụ của một sàn thương mại điện tử, có động cơ gợi ý hai lớp và có thể triển khai, mở rộng tiếp.
