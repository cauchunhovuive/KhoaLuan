# CHƯƠNG 4. CÀI ĐẶT VÀ TRIỂN KHAI HỆ THỐNG

## 4.1. Môi trường phát triển và công cụ

| Thành phần | Công cụ / phiên bản |
|---|---|
| Hệ điều hành | Windows 11 / Ubuntu 22.04 |
| Runtime backend | Node.js 20, npm 10 |
| Runtime ML | Python 3.11, pip |
| Cơ sở dữ liệu | PostgreSQL 15 (container) |
| Bộ đệm | Redis 7 (container) |
| Trình soạn mã | Visual Studio Code |
| Kiểm thử API | Postman, script Node.js tích hợp trong dự án |
| Quản lý mã nguồn | Git, GitHub |

## 4.2. Cài đặt backend

### 4.2.1. Cấu trúc mã nguồn

Mã nguồn backend chia theo tầng rõ ràng:

- `src/app.js`: khởi tạo Express, gắn middleware bảo mật, CORS, log, rate limit và bộ định tuyến.
- `src/config/`: kết nối Prisma, Redis và cấu hình logger.
- `src/routes/`: định nghĩa route và gắn middleware xác thực, phân quyền.
- `src/controllers/`: xử lý nghiệp vụ, là lớp duy nhất truy vấn cơ sở dữ liệu.
- `src/middleware/`: xác thực JWT, phân quyền, kiểm tra dữ liệu, xử lý lỗi tập trung.
- `src/services/mlService.js`: lớp gọi dịch vụ ML.
- `prisma/`: lược đồ dữ liệu, các script seed và script kiểm thử ML.

### 4.2.2. Xác thực và phân quyền

Middleware xác thực đọc header `Authorization: Bearer <token>`, kiểm tra chữ ký JWT, tìm người dùng trong cơ sở dữ liệu và gán vào `req.user`. Middleware phân quyền nhận danh sách vai trò được phép:

```
router.post('/clusters/run', protect, restrictTo('ADMIN'), clusterController.runClustering);
```

Với tài nguyên thuộc đối tác, controller kiểm tra thêm `partnerId` của tài nguyên so với `req.user.id` để chặn truy cập chéo giữa các shop.

### 4.2.3. Đệm bằng Redis

Các hàm `cacheGet`, `cacheSet`, `cacheDel` được bọc trong lớp cấu hình Redis. Controller đọc đệm trước, nếu không có mới truy vấn PostgreSQL rồi ghi lại với thời gian sống. Khi dữ liệu thay đổi (sửa sản phẩm, tạo đơn), các khoá liên quan được xóa để tránh dữ liệu cũ.

### 4.2.4. Dữ liệu mẫu

Dự án cung cấp bốn script seed chạy tuần tự khi khởi động container:

- `seed.js` — tài khoản quản trị, danh mục gốc.
- `seed-full.js` — 8 đối tác, hơn 100 sản phẩm kèm biến thể.
- `seed-new-models.js` — banner, flash sale, hoàn tiền, vi phạm, thông báo.
- `seed-ml-test.js` — lượt xem sản phẩm và đơn hàng để huấn luyện mô hình.

Dữ liệu mẫu giúp chạy thử toàn bộ luồng và kiểm tra mô hình ngay sau khi cài đặt, không cần nhập tay.

## 4.3. Cài đặt frontend

- **Định tuyến:** React Router chia ba nhánh `/admin`, `/partner` và các trang khách hàng. Các trang quản trị và đối tác được tải lười bằng `React.lazy` kèm `Suspense`, giảm dung lượng gói tải ban đầu.
- **Quản lý trạng thái:** Redux Toolkit với các slice xác thực, giỏ hàng, sản phẩm, cài đặt, thông báo và giao diện.
- **Gọi API:** một instance Axios duy nhất có interceptor tự gắn access token; khi gặp lỗi 401, interceptor gọi endpoint làm mới token rồi thực hiện lại yêu cầu.
- **Bảo vệ route:** thành phần `ProtectedRoute` kiểm tra vai trò trước khi cho phép vào trang; người dùng sai vai trò được chuyển về trang phù hợp.
- **Thành phần dùng lại:** thẻ sản phẩm, ảnh tải lười, phân trang, khung tải skeleton, widget chat nổi.
- **Gợi ý theo phiên:** module `sessionRecommender.js` sinh mã phiên, ghi nhận lượt xem và gọi endpoint gợi ý khi khách mở trang chi tiết sản phẩm.

## 4.4. Cài đặt dịch vụ ML

### 4.4.1. Phân cụm RFM – 

Lớp `RFMAnalyzer` tính ba chỉ số từ dữ liệu đơn hàng: `recency` là số ngày từ lần mua cuối tới thời điểm mua gần nhất của toàn bộ dữ liệu, `frequency` là số đơn, `monetary` là tổng giá trị. Lớp `` chuẩn hóa dữ liệu, thử các giá trị K, tính silhouette và giữ lại mô hình tốt nhất:

```
candidates = range(k_min, k_max + 1)
for k in candidates:
    
    score = silhouette_score(X_scaled, model.labels_)
```

Sau khi chọn K, mỗi cụm được mô tả bằng giá trị RFM trung bình và được đặt tên theo quy tắc: khách chi tiêu cao và mua gần đây là nhóm VIP, khách mua lâu chưa quay lại là nhóm cần kích hoạt lại.

### 4.4.2. Gợi ý theo phiên

Module `session_recommender.py` gồm bốn lớp tương ứng bốn kỹ thuật:

- `CoOccurrenceMatrix`: đếm cặp sản phẩm cùng phiên, có hàm gợi ý theo danh sách sản phẩm hiện tại.
- `SequenceBasedRecommender`: xây bảng chuyển tiếp bậc một và dự đoán sản phẩm tiếp theo.
- `HSPRecommender`: kết hợp mẫu phiên với độ phổ biến.
- `RICRecommender`: duy trì bảng điểm có hệ số quên α, hỗ trợ biến thể RIC-CIL dùng thông tin phiên hiện tại.

Lớp `SessionRecommender` bao ngoài các lớp trên, chịu trách nhiệm chọn chiến lược, trộn kết quả và trả về dạng danh sách `{ product_id, score, source }`.

### 4.4.3. API của dịch vụ ML

Dịch vụ FastAPI công bố 9 endpoint: kiểm tra tình trạng, thông tin mô hình, chạy phân cụm, gợi ý theo cụm, xem profile và thống kê cụm, huấn luyện mô hình phiên, gợi ý theo phiên. Mỗi endpoint khai báo mô hình dữ liệu đầu vào bằng Pydantic, nhờ đó tài liệu API (Swagger) được sinh tự động tại đường dẫn `/docs`.

## 4.5. Tích hợp giữa backend và dịch vụ ML

Lớp `mlService.js` đóng vai trò client:

- Đọc địa chỉ dịch vụ ML từ biến môi trường `ML_SERVICE_URL`.
- Gọi `fetch` với thời gian chờ 60 giây (đủ cho lần huấn luyện đầu tiên).
- Chuẩn hóa lỗi: nếu dịch vụ ML không phản hồi, backend trả về danh sách rỗng kèm cảnh báo thay vì làm hỏng toàn bộ trang.

Nhờ lớp trung gian này, controller nghiệp vụ không cần biết chi tiết về Python hay scikit-learn; muốn thay mô hình chỉ cần giữ nguyên hợp đồng API.

## 4.6. Triển khai bằng Docker

`docker-compose.yml` khai báo năm dịch vụ, trong đó:

- `postgres` dùng volume để dữ liệu không mất khi khởi động lại container.
- `backend` chờ `postgres` sẵn sàng, chạy `prisma db push`, seed dữ liệu rồi khởi động máy chủ.
- `ml-service` build từ `backend/ml/Dockerfile.ml`, chỉ cài các thư viện cần thiết (FastAPI, scikit-learn, pandas, numpy) để giữ image nhỏ.
- `frontend` build bằng Vite rồi phục vụ bản tĩnh qua Nginx.
- Cả năm dịch vụ nằm trong một mạng nội bộ, chỉ các cổng 3000, 5000, 8000 được mở ra ngoài.

Quy trình triển khai gồm ba lệnh:

```
docker-compose build
docker-compose up -d
docker-compose logs -f backend
```

Khi log backend xuất hiện thông báo khởi động hoàn tất, hệ thống sẵn sàng tại các địa chỉ đã cấu hình.

## 4.7. Một số đoạn mã tiêu biểu

Gợi ý theo phiên phía máy chủ API:

```
const result = await callML('/session/recommend', {
  method: 'POST',
  body: JSON.stringify({ session_id, items, strategy, top_n }),
});
res.json({ success: true, data: result.recommendations });
```

Ghi nhận lượt xem để làm dữ liệu huấn luyện:

```
await prisma.productView.create({
  data: { productId, userId: req.user?.id ?? null, sessionId },
});
```

Hai đoạn mã trên cho thấy nguyên tắc chung: máy chủ API là nơi duy nhất ghi dữ liệu, còn dịch vụ ML chỉ nhận dữ liệu qua HTTP và trả kết quả đã xếp hạng.
