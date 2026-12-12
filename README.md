# KhoaLuan — Website thương mại điện tử tích hợp gợi ý sản phẩm cá nhân hóa

KhoaLuan là dự án khóa luận xây dựng website mua sắm với ba vai trò: khách hàng, đối tác bán hàng và quản trị viên. Phần gợi ý sản phẩm sử dụng chuỗi lượt xem trong phiên truy cập để đề xuất sản phẩm ngay trên trang chi tiết.

- [Tính năng](#tính-năng)
- [Kiến trúc và công nghệ](#kiến-trúc-và-công-nghệ)
- [Chạy bằng Docker](#chạy-bằng-docker)
- [Chạy từng thành phần](#chạy-từng-thành-phần)
- [Gợi ý sản phẩm theo phiên](#gợi-ý-sản-phẩm-theo-phiên)
- [API chính](#api-chính)
- [Cấu trúc và dữ liệu dự án](#cấu-trúc-và-dữ-liệu-dự-án)
- [Xử lý lỗi thường gặp](#xử-lý-lỗi-thường-gặp)

## Tính năng

| Vai trò | Chức năng |
| --- | --- |
| **Khách vãng lai** | Xem và tìm kiếm sản phẩm, lọc theo danh mục, xem trang cửa hàng, xem Flash Sale và nhận gợi ý dựa trên sản phẩm đã xem trong phiên. |
| **Khách hàng** | Đăng ký và đăng nhập, quản lý hồ sơ và địa chỉ giao hàng, thêm sản phẩm vào giỏ, áp dụng mã giảm giá, đặt hàng, theo dõi đơn, yêu cầu hoàn trả, đánh giá sản phẩm, theo dõi cửa hàng và nhắn tin với đối tác. |
| **Đối tác bán hàng** | Đăng ký cửa hàng và chờ duyệt, quản lý thông tin cửa hàng và sản phẩm, xử lý đơn hàng có sản phẩm của mình, xem doanh thu, quản lý mã giảm giá, phản hồi đánh giá và nhắn tin với khách hàng. |
| **Quản trị viên** | Theo dõi thống kê, quản lý người dùng, xét duyệt đối tác, quản lý danh mục, sản phẩm và đơn hàng, xử lý hoàn trả và vi phạm, cấu hình banner, mã giảm giá, Flash Sale và xem nhật ký hoạt động. |

Website hỗ trợ đặt hàng với COD, chuyển khoản ngân hàng, MoMo và VNPay. Đăng nhập bằng Google và thanh toán qua các cổng bên ngoài cần cấu hình riêng.

## Kiến trúc và công nghệ

```mermaid
flowchart TB
    Browser["Trình duyệt"] --> Web["Frontend · React và Vite"]
    Web -->|"REST API /api"| API["Backend · Node.js và Express"]
    API -->|"Prisma ORM"| DB[("PostgreSQL")]
    API -->|"Bộ nhớ đệm"| Cache[("Redis")]
    API -->|"Lượt xem và chuỗi sản phẩm"| ML["Dịch vụ gợi ý · Python và FastAPI"]
    API <-->|"Xác thực và thanh toán"| External["Google OAuth · MoMo · VNPay"]
```

| Thành phần | Công nghệ và trách nhiệm |
| --- | --- |
| **Frontend Web** | React 18, Vite, Tailwind CSS, Redux Toolkit và React Router. Hiển thị khu vực mua sắm, kênh đối tác và trang quản trị. |
| **Backend API** | Node.js, Express và Prisma. Chứa các mô-đun nghiệp vụ, xử lý xác thực JWT, phân quyền, đơn hàng, thanh toán và giao tiếp với dịch vụ gợi ý. |
| **Dịch vụ gợi ý** | Python 3.11, FastAPI, Uvicorn và pandas. Học từ lịch sử lượt xem do Backend gửi và xếp hạng sản phẩm cho phiên hiện tại. |
| **Lưu trữ** | PostgreSQL 15 cho dữ liệu nghiệp vụ. Redis 7 lưu đệm một số truy vấn sản phẩm và danh sách sản phẩm tương tự, phổ biến. |
| **Triển khai cục bộ** | Docker Compose khai báo năm dịch vụ: `frontend`, `backend`, `ml-service`, `postgres` và `redis`. |

Backend là một ứng dụng Express chứa nhiều mô-đun nghiệp vụ. Dịch vụ gợi ý chạy thành tiến trình riêng và nhận yêu cầu HTTP từ Backend. Trong môi trường phát triển, Vite chuyển tiếp `/api` đến Backend.

## Chạy bằng Docker

Cần Git và Docker có Compose. Mở terminal tại thư mục chứa `docker-compose.yml`.

```bash
git clone https://github.com/cauchunhovuive/KhoaLuan.git
cd KhoaLuan
```

### 1. Cấu hình biến môi trường

Tạo tệp `.env` ở thư mục gốc. Nếu đã có tệp, đối chiếu các biến dưới đây với cấu hình hiện tại. Các giá trị mẫu dành cho cơ sở dữ liệu mới dùng để phát triển hoặc trình diễn.

```dotenv
NODE_ENV=development
PORT=5000
FRONTEND_URL=http://localhost:3000
VITE_API_URL=/api

POSTGRES_DB=khoaluan
POSTGRES_USER=khoaluan
POSTGRES_PASSWORD=khoaluan_dev_password
DATABASE_URL=postgresql://khoaluan:khoaluan_dev_password@postgres:5432/khoaluan?schema=public
REDIS_URL=redis://redis:6379
ML_SERVICE_URL=http://ml-service:8000

JWT_SECRET=replace-with-a-random-access-secret
JWT_REFRESH_SECRET=replace-with-a-different-random-refresh-secret
JWT_EXPIRES_IN=15m
JWT_REFRESH_EXPIRES_IN=30d
```

Thay hai giá trị JWT bằng hai chuỗi ngẫu nhiên khác nhau. Các trường trong `DATABASE_URL` phải khớp với cấu hình PostgreSQL. Trong Docker, dùng tên dịch vụ `postgres`, `redis` và `ml-service` để các container kết nối với nhau.

| Tích hợp tùy chọn | Biến cấu hình |
| --- | --- |
| **Google OAuth** | Đặt `GOOGLE_CLIENT_ID` và `GOOGLE_CLIENT_SECRET` trong `.env` ở thư mục gốc hoặc trong `backend/.env`. Với Docker cục bộ, thêm `http://localhost:5000/api/auth/google/callback` vào **Authorized redirect URIs** của OAuth client. Khi triển khai, đặt `GOOGLE_CALLBACK_URL` trong môi trường triển khai thành URL callback công khai của backend và đặt `FRONTEND_URL` thành URL của website. |
| **VNPay** | `VNP_TMN_CODE`, `VNP_HASH_SECRET`, `VNP_URL`, `VNP_RETURN_URL`, `VNP_IPN_URL`. |
| **MoMo** | `MOMO_PARTNER_CODE`, `MOMO_ACCESS_KEY`, `MOMO_SECRET_KEY`, `MOMO_API_URL`, `MOMO_REDIRECT_URL`, `MOMO_IPN_URL`. |

Có thể bỏ qua các biến tích hợp bên ngoài khi chỉ chạy demo bằng email và COD. Các callback và IPN thanh toán cần trỏ đến đúng route Backend. IPN do máy chủ đối tác gửi nên địa chỉ cấu hình phải truy cập được từ dịch vụ thanh toán.

### 2. Khởi động hệ thống

```bash
docker compose up --build -d
docker compose ps
docker compose logs -f backend ml-service
```

Khi khởi động, [`backend/start.sh`](backend/start.sh) đợi PostgreSQL, chạy `prisma db push` và nạp dữ liệu mẫu trước khi mở API. Cấu hình Compose hiện tại phục vụ phát triển và trình diễn. Hãy dùng cơ sở dữ liệu riêng vì quy trình khởi động có bước nạp dữ liệu mẫu.

| Thành phần | Địa chỉ từ máy đang chạy Docker |
| --- | --- |
| Website | [http://localhost:3000](http://localhost:3000) |
| Kiểm tra Backend | [http://localhost:5000/api/health](http://localhost:5000/api/health) |
| Kiểm tra FastAPI | [http://localhost:8000/health](http://localhost:8000/health) |
| Swagger UI của FastAPI | [http://localhost:8000/docs](http://localhost:8000/docs) |
| PostgreSQL | `localhost:5432` |
| Redis | `localhost:6379` |

Dừng hệ thống bằng `docker compose down`. Lệnh này giữ lại volume dữ liệu PostgreSQL.

### Tài khoản trình diễn

Các tài khoản dưới đây được tạo bởi [`backend/prisma/seed.js`](backend/prisma/seed.js) khi nạp dữ liệu mẫu. Chỉ dùng các tài khoản này trong môi trường phát triển.

| Vai trò | Email | Mật khẩu demo | Khu vực |
| --- | --- | --- | --- |
| Khách hàng | `customer1@test.com` | `customer123` | `/` |
| Đối tác đã duyệt | `partner1@shop.com` | `partner123` | `/partner` |
| Quản trị viên | `admin@khoaluan.com` | `admin123` | `/admin` |

## Chạy từng thành phần

Cần Node.js, npm và Python 3.11 trên máy, cùng PostgreSQL và Redis đang chạy. Mở mỗi thành phần trong một terminal riêng từ thư mục gốc của dự án.

**Backend.** Trong `backend/`, tạo `.env` từ [`.env.example`](backend/.env.example) nếu chưa có. Đặt `DATABASE_URL` và `REDIS_URL` theo địa chỉ truy cập từ máy. Nếu dùng các cổng cục bộ mặc định, máy chủ trong hai URL là `localhost:5432` và `localhost:6379`. Đặt `ML_SERVICE_URL=http://localhost:8000` và cấu hình hai JWT secret.

```bash
cd backend
npm ci
npm run prisma:generate
npm run prisma:push
npm run prisma:seed
npm run dev
```

Lệnh `prisma:seed` nạp dữ liệu mẫu cơ bản. Để có dữ liệu lượt xem cho demo gợi ý, chạy thêm `node prisma/seed-full.js`, `node prisma/seed-new-models.js` và `node prisma/seed-ml-test.js` theo thứ tự từ `backend/` trên cơ sở dữ liệu demo.

**Dịch vụ gợi ý.** Từ thư mục gốc, chạy trong môi trường Python 3.11, ưu tiên môi trường ảo.

```bash
cd backend/ml
python -m pip install -r requirements.txt
python -m uvicorn clustering.api:app --host 127.0.0.1 --port 8000
```

**Frontend.** Tạo `frontend/.env` từ [`frontend/.env.example`](frontend/.env.example) nếu cần tùy chỉnh. Mặc định Vite chuyển tiếp `/api` đến `http://localhost:5000`.

```bash
cd frontend
npm ci
npm run dev
```

Lệnh `npm run build` trong `frontend/` tạo bản build ở `frontend/dist/`. Khi phục vụ bản build, cấu hình máy chủ web chuyển các đường dẫn của React Router về `index.html` và chuyển `/api` đến Backend, hoặc đặt `VITE_API_URL` phù hợp trước khi build.

## Gợi ý sản phẩm theo phiên

1. Khi người dùng mở trang chi tiết sản phẩm, Frontend cập nhật chuỗi sản phẩm đã xem trong `sessionStorage` và ghi lượt xem vào bảng `ProductView` qua API. Với khách vãng lai, trình duyệt gửi một mã khách riêng để tách lịch sử tương tác.
2. Backend đọc tối đa 10.000 lượt xem gần nhất từ PostgreSQL. Dịch vụ Python sắp xếp lượt xem theo người dùng và thời gian, bắt đầu phiên mới khi hai lượt liên tiếp cách nhau **hơn 30 phút**, và giữ các phiên có ít nhất hai lượt xem để học quan hệ giữa sản phẩm.
3. Dịch vụ gợi ý giữ mô hình trong bộ nhớ và cần ít nhất năm phiên hợp lệ để huấn luyện. Khi đã có mô hình, cơ chế cập nhật tự động kiểm tra dữ liệu mới theo khoảng tối thiểu 300 giây.
4. Giao diện trang chi tiết mặc định gọi **HSP**. HSP xếp hạng theo hai sản phẩm gần nhất (`P2`), rồi bổ sung theo sản phẩm gần nhất (`P1`) và độ phổ biến (`P0`). **RIC** xếp hạng dựa trên sản phẩm cùng xuất hiện trong các phiên và cập nhật điểm theo chuỗi lượt xem. API cũng hỗ trợ `ric_cil`, `cooccurrence`, `sequence`, `hybrid` và `popularity`.
5. Backend bổ sung tên, giá và ảnh cho các sản phẩm được đề xuất. Khi API Express trả danh sách gợi ý rỗng, trang chi tiết gọi API sản phẩm tương tự để lấy các mặt hàng cùng danh mục.

Tham khảo phương pháp HSP và RIC trong bài [Session-Based Recommendations for e-Commerce with Graph-Based Data Modeling](https://doi.org/10.3390/app13010394) của Delianidi và cộng sự (2023).

Tên route `/recommendations/personalized` được giữ để phục vụ trang chủ. Hiện route này trả sản phẩm phổ biến còn hàng, xếp theo lượt bán và điểm đánh giá. Gợi ý dựa trên chuỗi sản phẩm đã xem được thực hiện qua `/api/ml/session/recommend`. Các route `/api/clusters` và trường dữ liệu liên quan vẫn còn trong Backend cho chức năng quản trị cũ.

## API chính

Backend dùng tiền tố `/api`. Với route cần đăng nhập, gửi header `Authorization: Bearer <token>`. `POST /api/auth/login` trả access token ở `data.token` và refresh token ở `data.refreshToken`.

| Nhóm | Endpoint tiêu biểu | Quyền truy cập |
| --- | --- | --- |
| Xác thực | `POST /api/auth/register`, `POST /api/auth/login`, `POST /api/auth/refresh`, `GET /api/auth/me` | Đăng ký, đăng nhập và làm mới token dùng thông tin xác thực tương ứng. `/me` cần access token. |
| Danh mục và sản phẩm | `GET /api/categories`, `GET /api/products`, `GET /api/products/slug/:slug`, `POST /api/products/:id/view` | Công khai. API ghi lượt xem nhận JWT tùy chọn hoặc `guestId`. |
| Giỏ hàng | `GET /api/cart`, `POST /api/cart`, `PUT /api/cart/:productId`, `DELETE /api/cart/:productId` | Đăng nhập. |
| Đơn hàng | `GET /api/orders`, `POST /api/orders`, `GET /api/orders/:id`, `PUT /api/orders/:id/cancel` | Đăng nhập và có quyền truy cập đơn hàng. |
| Địa chỉ và mã giảm giá | `GET /api/addresses`, `POST /api/addresses`, `GET /api/coupons/available`, `POST /api/coupons/validate` | Đăng nhập. |
| Đánh giá và tin nhắn | `GET /api/reviews/product/:productId`, `POST /api/reviews`, `GET /api/chat/conversations` | Xem đánh giá công khai. Gửi đánh giá và xem hội thoại cần đăng nhập. |
| Thanh toán | `POST /api/payments/momo/create`, `POST /api/payments/vnpay/create`, `GET /api/payments/status/:orderId` | Đăng nhập và có quyền truy cập đơn hàng. |
| Gợi ý | `POST /api/ml/session/recommend`, `GET /api/recommendations/similar/:productId`, `GET /api/recommendations/trending`, `GET /api/recommendations/personalized` | Công khai, riêng `/personalized` cần đăng nhập. |
| Đối tác | `POST /api/partner/register`, `GET /api/partner/dashboard`, `GET /api/partner/products`, `GET /api/partner/orders` | Đăng ký công khai. Các endpoint nghiệp vụ cần vai trò `PARTNER`. |
| Quản trị | `GET /api/dashboard/stats`, `GET /api/users`, `GET /api/partner/admin/all`, `GET /api/orders/admin/all`, `GET /api/audit` | Vai trò `ADMIN`. |

Xem danh sách nhóm route trong [`backend/src/routes/index.js`](backend/src/routes/index.js). Các route cập nhật và quyền truy cập cụ thể nằm trong từng tệp route.

**FastAPI nội bộ.** Dịch vụ Python cung cấp `GET /health`, `GET /info`, `POST /session/train` và `POST /session/recommend` trên cổng 8000. Base URL và tên trường JSON khác với API Express: Express nhận `sessionItems`, `topN`, `excludeSessionItems`, còn FastAPI nhận `session_items`, `top_n`, `exclude_session_items`. Backend tự chuyển đổi và gửi dữ liệu lịch sử. Route huấn luyện được gọi trực tiếp ở FastAPI.

### Kiểm tra nhanh

Sau khi chạy hệ thống, mở PowerShell và kiểm tra hai dịch vụ:

```powershell
Invoke-RestMethod 'http://localhost:5000/api/health'
Invoke-RestMethod 'http://localhost:8000/health'
(Invoke-RestMethod 'http://localhost:5000/api/ml/health').data.healthy
```

Để kiểm tra gợi ý trên giao diện, mở website với dữ liệu demo, xem lần lượt vài sản phẩm và quan sát khu vực gợi ý ở cuối trang chi tiết sản phẩm. Để kiểm tra một API có phân quyền bằng Postman, đăng nhập tại `POST /api/auth/login`, lấy `data.token` rồi gửi token đến `GET /api/auth/me`.

Để gọi gợi ý theo phiên qua API Express, lấy ID sản phẩm từ danh sách rồi gửi chuỗi theo đúng thứ tự người dùng đã xem:

```powershell
$api = 'http://localhost:5000/api'
$catalog = Invoke-RestMethod "$api/products?limit=2"
$session = @{
  sessionItems = @($catalog.data.products | ForEach-Object { $_.id })
  topN = 5
  strategy = 'hsp'
  excludeSessionItems = $true
} | ConvertTo-Json -Compress

Invoke-RestMethod "$api/ml/session/recommend" -Method Post -ContentType 'application/json' -Body $session
```

## Cấu trúc và dữ liệu dự án

| Đường dẫn | Nội dung |
| --- | --- |
| [`frontend/src/`](frontend/src/) | Trang React, thành phần giao diện, Redux store và các hàm gọi API. |
| [`backend/src/`](backend/src/) | Express API, routes, controllers, middleware và tích hợp các dịch vụ. |
| [`backend/prisma/`](backend/prisma/) | Schema PostgreSQL, sơ đồ DBML và các script nạp dữ liệu mẫu. |
| [`backend/ml/`](backend/ml/) | Ứng dụng FastAPI và thuật toán gợi ý theo phiên. |
| [`docker-compose.yml`](docker-compose.yml) | Cấu hình các container, mạng nội bộ và volume PostgreSQL. |
| [`report/src/`](report/src/) | Nội dung các chương của báo cáo khóa luận. |

[Schema Prisma](backend/prisma/schema.prisma) hiện có 28 mô hình dữ liệu. Các nhóm chính gồm tài khoản và địa chỉ (`User`, `Address`), danh mục và sản phẩm (`Category`, `Product`, `ProductVariant`), giao dịch (`CartItem`, `Order`, `OrderItem`, `Coupon`, `Refund`) và dữ liệu tương tác (`ProductView`). [`backend/prisma/schema.dbml`](backend/prisma/schema.dbml) là bản mô hình hóa để xem sơ đồ quan hệ.

Hai notebook đọc [`sql.csv`](sql.csv) từ thư mục gốc. Chạy chúng bằng Jupyter với các thư viện ở phần import của từng notebook.

- [`phan_tich_du_lieu_data.ipynb`](phan_tich_du_lieu_data.ipynb) phân tích chất lượng dữ liệu, lượt xem và các phiên, rồi xuất [`df_sessions.csv`](df_sessions.csv).
- [`phan_tich_hanh_vi_san_pham.ipynb`](phan_tich_hanh_vi_san_pham.ipynb) phân tích hành vi xem lại, mẫu thời gian, timestamp trùng và sản phẩm cùng xuất hiện trong phiên.

## Xử lý lỗi thường gặp

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| ML báo `Could not import module "api"` | Build lại dịch vụ bằng `docker compose up --build -d ml-service` để dùng entrypoint `clustering.api:app`. Nếu chạy riêng, đứng trong `backend/ml/` trước khi chạy Uvicorn. |
| Backend không kết nối được PostgreSQL | Đối chiếu `DATABASE_URL` với cấu hình PostgreSQL. Dùng `postgres` trong container và `localhost` khi kết nối từ máy. Nếu đã có volume, PostgreSQL dùng thông tin tài khoản đã khởi tạo trong volume đó. |
| Backend có thông báo khởi động nhưng bảng hoặc dữ liệu mẫu bị thiếu | Đọc log của `prisma db push` và các script seed. Dòng cuối của script khởi động có thể xuất hiện dù một bước trước đó báo lỗi. |
| Trang chi tiết chỉ có sản phẩm tương tự | Kiểm tra `/api/ml/health`, dữ liệu `ProductView` và log dịch vụ gợi ý. Mô hình cần ít nhất năm phiên hợp lệ để huấn luyện lần đầu. |
| Google đăng nhập không thành công | Kiểm tra cặp khóa OAuth, đảm bảo callback đã đăng ký giống `GOOGLE_CALLBACK_URL` và `FRONTEND_URL` trỏ đúng website. |
| Postman trả 404 cho `POST /api/ml/session/train` | Dùng `POST http://localhost:8000/session/train` khi cần gọi trực tiếp. Một số script cũ trong `backend/prisma/` vẫn tham chiếu đường dẫn Express đã bỏ. |

Giữ `.env` và khóa dịch vụ bên ngoài trên máy chạy ứng dụng. Khi chia sẻ mã nguồn, dùng thông số mẫu thay cho thông tin xác thực đang sử dụng.
