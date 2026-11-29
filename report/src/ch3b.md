## 3.5. Thiết kế cơ sở dữ liệu

Cơ sở dữ liệu gồm 20+ bảng, chia thành các nhóm chức năng. Các bảng chính:

| Bảng | Khoá chính | Trường quan trọng | Quan hệ |
|---|---|---|---|
| `User` | id | email, password, role, isApproved, clusterId, totalSpent, orderCount, lastPurchaseAt | 1–n với Order, Review, ProductView |
| `Category` | id | name, slug, image | 1–n với Product |
| `Product` | id | name, slug, price, stock, images, rating, partnerId, categoryId | n–1 với Category, User (partner) |
| `ProductVariant` | id | color, size, storage, price, stock | n–1 với Product |
| `Order` | id | totalAmount, status, paymentMethod, paymentStatus, userId, couponId | 1–n với OrderItem |
| `OrderItem` | id | quantity, price, productId, orderId | n–1 với Order, Product |
| `CartItem` | id | quantity, userId, productId | n–1 với User, Product |
| `Review` | id | rating, comment, reply, productId, userId | n–1 với Product, User |
| `Cluster` | id | name, description, color, userCount | 1–n với ClusterRule, User |
| `ClusterRule` | id | metricName, minValue, maxValue, clusterId | n–1 với Cluster |
| `Recommendation` | id | score, reason, userId, clusterId, productId | n–1 với User, Cluster, Product |
| `ProductView` | id | userId, sessionId, productId, createdAt | Dữ liệu cho gợi ý theo phiên |
| `Coupon` | id | code, type, value, minOrder, usageLimit, expiryDate | 1–n với CouponUsage |
| `Refund` | id | reason, status, amount, orderId | n–1 với Order |
| `Violation` | id | reason, status, targetType, targetId | Báo cáo vi phạm |
| `Conversation`, `Message` | id | participants, content, createdAt | Chat khách – shop |
| `AuditLog` | id | action, entity, userId, createdAt | Truy vết hành động |

Một số quyết định thiết kế đáng chú ý:

- **Chỉ số RFM lưu sẵn trên bảng `User`** (`totalSpent`, `orderCount`, `lastPurchaseAt`) để không phải tổng hợp lại toàn bộ đơn hàng mỗi lần chạy phân cụm. Khi đơn hàng thay đổi trạng thái, các chỉ số này được cập nhật tương ứng.
- **`ProductView` lưu cả `sessionId` và `userId`**: `sessionId` do trình duyệt sinh ra giúp nhận diện khách vãng lai, còn `userId` dùng khi khách đã đăng nhập. Đây là nguồn dữ liệu duy nhất cho mô hình gợi ý theo phiên.
- **`Recommendation` lưu lý do gợi ý** (`reason`) để giao diện có thể giải thích “vì sao sản phẩm này được đề xuất”, tăng độ tin cậy với người dùng.
- **Xóa mềm sản phẩm** bằng cờ trạng thái thay vì xóa vật lý, tránh làm hỏng dữ liệu đơn hàng cũ.

## 3.6. Thiết kế API

Máy chủ API theo phong cách REST, tiền tố `/api`, dữ liệu trao đổi dạng JSON. Các nhóm endpoint chính:

| Nhóm | Endpoint tiêu biểu | Quyền |
|---|---|---|
| Xác thực | `POST /auth/register`, `POST /auth/login`, `POST /auth/refresh`, `GET /auth/me`, `PUT /auth/profile` | Public / Protected |
| Sản phẩm | `GET /products`, `GET /products/:id`, `POST /products`, `PUT /products/:id`, `DELETE /products/:id` | Public / ADMIN, PARTNER |
| Giỏ hàng | `GET /cart`, `POST /cart`, `PUT /cart/:id`, `DELETE /cart/:id` | Protected |
| Đơn hàng | `POST /orders`, `GET /orders`, `PUT /orders/:id/status`, `PUT /orders/:id/cancel`, `POST /orders/:id/rebuy` | Protected / PARTNER |
| Đối tác | `POST /partner/register`, `GET /partner/dashboard`, `GET /partner/revenue`, `PUT /partner/orders/:id/status` | PARTNER |
| Phân cụm | `GET /clusters`, `POST /clusters/run`, `GET /clusters/stats` | ADMIN |
| Gợi ý | `GET /recommendations/personalized`, `GET /recommendations/trending`, `GET /recommendations/similar/:productId` | Public / Protected |
| ML | `POST /ml/session/recommend`, `POST /ml/session/train`, `GET /ml/health` | Public / ADMIN |

Quy ước phản hồi thống nhất: thành công trả `{ success: true, data, pagination? }`, lỗi trả `{ success: false, message }` kèm mã HTTP phù hợp. Danh sách đều hỗ trợ `page`, `limit` và mặc định 10 phần tử mỗi trang.

## 3.7. Thiết kế mô hình gợi ý

### 3.7.1. Pipeline phân cụm khách hàng

Quy trình phân cụm gồm các bước:

1. **Thu thập đơn hàng:** lấy các đơn đã hoàn thành của từng khách hàng.
2. **Tính RFM:** với mỗi khách, tính số ngày từ lần mua cuối (R), số đơn (F), tổng chi tiêu (M).
3. **Chuẩn hóa:** đưa ba chỉ số về cùng thang đo bằng StandardScaler.
4. **Chọn K:** thử các giá trị K ứng viên, huấn luyện K-Means cho từng phương án, tính silhouette trung bình và chọn K có điểm cao nhất.
5. **Gán nhãn cụm:** đặt tên cụm theo đặc điểm RFM, ví dụ “Khách hàng VIP”, “Khách hàng tiềm năng”, “Khách hàng mới”, “Khách hàng cần kích hoạt lại”.
6. **Lưu kết quả:** ghi `clusterId` cho từng khách và danh sách profile cụm để giao diện hiển thị.

Kết quả phân cụm được dùng cho endpoint gợi ý theo cụm: với mỗi cụm, hệ thống chọn các sản phẩm có điểm tương tác cao nhất trong nhóm khách thuộc cụm đó.

### 3.7.2. Pipeline gợi ý theo phiên

1. **Dựng phiên:** từ bảng `ProductView`, nhóm các lượt xem theo `sessionId` (hoặc `userId` khi đã đăng nhập), sắp xếp theo thời gian.
2. **Huấn luyện:** xây ma trận đồng xuất hiện, ma trận chuyển tiếp Markov, cấu trúc mẫu phiên cho HSP và bảng điểm RIC với hệ số quên α.
3. **Suy luận:** nhận danh sách sản phẩm khách đang xem, chạy chiến lược được chọn, trộn kết quả và cắt lấy `top_n`.
4. **Loại trùng:** nếu `exclude_session_items = true`, bỏ các sản phẩm đã có trong phiên hiện tại.
5. **Fallback:** nếu không đủ dữ liệu, trả danh sách theo độ phổ biến.

Bảng tham số của endpoint gợi ý theo phiên:

| Tham số | Kiểu | Mặc định | Ý nghĩa |
|---|---|---|---|
| `session_id` | chuỗi | — | Mã phiên hiện tại |
| `items` | mảng | rỗng | Danh sách sản phẩm đang xem trong phiên |
| `strategy` | chuỗi | `hybrid` | Chiến lược gợi ý |
| `top_n` | số nguyên | 10 | Số sản phẩm trả về |
| `alpha` | số thực | 0.3 | Hệ số quên cho RIC, trong khoảng 0.1–0.9 |
| `exclude_session_items` | logic | `true` | Không gợi ý lại sản phẩm đã xem trong phiên |

### 3.7.3. Cơ chế tự động huấn luyện lại

Mô hình phiên được huấn luyện lại theo hai cách:

- **Tự động:** mỗi lần có yêu cầu gợi ý, dịch vụ ML so sánh số lượt xem hiện có với số lượt tại lần huấn luyện trước. Nếu có dữ liệu mới và đã qua khoảng chờ tối thiểu (5 phút), mô hình được huấn luyện lại trước khi trả kết quả.
- **Thủ công:** quản trị viên bấm nút huấn luyện trên giao diện, gọi endpoint huấn luyện để bỏ qua khoảng chờ.

Cơ chế này cân bằng giữa độ mới của mô hình và chi phí tính toán: gợi ý không bị cũ nhưng cũng không huấn luyện lại ở mọi yêu cầu.

## 3.8. Thiết kế giao diện

Giao diện chia theo vai trò, mỗi vai trò có bố cục riêng:

- **Khách hàng:** thanh điều hướng trên cùng, banner và khối gợi ý ở trang chủ, lưới sản phẩm, trang chi tiết có ảnh, biến thể, đánh giá và sản phẩm tương tự; widget chat nổi ở góc phải dưới.
- **Đối tác:** sidebar màu xanh lá với các mục dashboard, sản phẩm, đơn hàng, đánh giá, mã giảm giá, chat; nội dung giới hạn trong khung rộng để dễ đọc trên màn hình lớn.
- **Quản trị viên:** sidebar có thể thu gọn, dashboard dạng thẻ thống kê, các trang danh sách dùng bảng có phân trang và bộ lọc; trang phân cụm và kiểm tra ML trình bày bằng tiếng Việt.

Nguyên tắc thiết kế giao diện:

- Mỗi thao tác bất đồng bộ đều có trạng thái tải (skeleton hoặc spinner) và thông báo kết quả.
- Danh sách dài dùng phân trang 10 phần tử để giảm tải và đồng bộ trải nghiệm.
- Hình ảnh tải lười khi cuộn tới gần vùng nhìn thấy, kèm hiệu ứng mờ dần.
- Bảng màu chủ đạo xanh dương cho khách hàng, xanh lá cho đối tác, giúp phân biệt ngữ cảnh khi chuyển vai trò.

## 3.9. Thiết kế bảo mật và phân quyền

- **Xác thực:** access token JWT 15 phút, refresh token 30 ngày; mật khẩu băm bcrypt; đăng nhập Google qua OAuth 2.0.
- **Phân quyền:** middleware kiểm tra vai trò theo từng route, ví dụ chỉ ADMIN được chạy phân cụm, chỉ PARTNER được cập nhật đơn của shop mình.
- **Kiểm soát dữ liệu:** đối tác chỉ đọc/ghi được tài nguyên thuộc shop mình; truy vấn luôn kèm điều kiện `partnerId`.
- **Bảo vệ tầng HTTP:** Helmet đặt header an toàn, CORS giới hạn nguồn, rate limit chặn dò quét, Joi kiểm tra dữ liệu đầu vào.
- **Truy vết:** các hành động quản trị quan trọng ghi vào `AuditLog` kèm người thực hiện và thời điểm.
