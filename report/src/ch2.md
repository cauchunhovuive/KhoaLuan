# CHƯƠNG 2. CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ LIÊN QUAN

## 2.1. Kiến trúc Microservice

Microservice là kiến trúc phần mềm trong đó ứng dụng được chia thành các dịch vụ nhỏ, độc lập, mỗi dịch vụ đảm nhận một nhóm chức năng nghiệp vụ và có thể được phát triển, triển khai, mở rộng riêng mà không ảnh hưởng đến toàn hệ thống. Các dịch vụ giao tiếp với nhau qua API hoặc giao thức mạng, thường là HTTP/REST.

Theo Martin Fowler, kiến trúc microservice giúp phần mềm dễ thích ứng với thay đổi nghiệp vụ và hỗ trợ bảo trì, mở rộng tốt hơn mô hình nguyên khối [5]. Ba lợi ích thường được nhắc đến:

- **Mở rộng có chọn lọc:** chỉ dịch vụ chịu tải cao cần nhân bản, không phải nhân bản toàn bộ ứng dụng.
- **Cô lập lỗi:** một dịch vụ gặp sự cố không kéo theo toàn hệ thống ngừng hoạt động.
- **Độc lập công nghệ:** mỗi dịch vụ có thể dùng ngôn ngữ, thư viện phù hợp với bài toán của nó.

Trong đề tài này, kiến trúc microservice được áp dụng ở mức thực dụng: ba tiến trình độc lập (máy chủ API, dịch vụ ML và ứng dụng web) cùng hai dịch vụ hạ tầng (PostgreSQL, Redis). Dịch vụ ML dùng Python vì hệ sinh thái học máy mạnh, trong khi máy chủ API và ứng dụng web dùng JavaScript để chia sẻ ngôn ngữ và giảm chi phí chuyển đổi ngữ cảnh khi phát triển.

## 2.2. Node.js và Express.js

Node.js là môi trường chạy JavaScript phía máy chủ, xây dựng trên nhân V8 của Chrome. Nhờ mô hình bất đồng bộ, hướng sự kiện và cơ chế non-blocking I/O, Node.js xử lý tốt nhiều kết nối đồng thời với mức tiêu thụ tài nguyên thấp, phù hợp cho các API và dịch vụ web [6].

Express.js là framework web tối giản chạy trên Node.js, cung cấp hệ thống middleware, định tuyến và xử lý yêu cầu/phản hồi. Middleware của Express cho phép xếp chồng các bước xử lý như xác thực, phân quyền, kiểm tra dữ liệu đầu vào, ghi log và xử lý lỗi theo một thứ tự rõ ràng [7]. Trong đề tài, Express đảm nhận vai trò “cửa ngõ” của toàn bộ hệ thống: mọi yêu cầu từ trình duyệt đều đi qua chuỗi middleware trước khi tới controller nghiệp vụ.

## 2.3. ReactJS

React là thư viện JavaScript mã nguồn mở do Meta phát triển, dùng để xây dựng giao diện người dùng theo mô hình thành phần (component). React chỉ tập trung vào lớp hiển thị, cho phép lập trình viên kết hợp thêm thư viện định tuyến, quản lý trạng thái và gọi API [8].

React sử dụng cơ chế cập nhật giao diện dựa trên sự thay đổi trạng thái: khi dữ liệu thay đổi, React tính toán lại cây thành phần và chỉ cập nhật phần giao diện thực sự thay đổi. Cách làm này giúp giao diện nhiều trạng thái (giỏ hàng, bộ lọc, phân trang) vẫn dễ kiểm soát.

Trong đề tài, React kết hợp với Vite để tăng tốc độ phát triển, Redux Toolkit để quản lý trạng thái dùng chung (xác thực, giỏ hàng, thông báo) và Tailwind CSS để xây dựng giao diện nhanh, thống nhất.

## 2.4. PostgreSQL và Prisma ORM

PostgreSQL là hệ quản trị cơ sở dữ liệu quan hệ mã nguồn mở, tuân thủ mạnh chuẩn SQL, hỗ trợ giao dịch ACID, khoá ngoại, chỉ mục phức hợp và nhiều kiểu dữ liệu nâng cao [11]. Với dữ liệu thương mại điện tử có quan hệ chặt chẽ giữa người dùng, sản phẩm, đơn hàng và đánh giá, mô hình quan hệ giúp đảm bảo tính toàn vẹn dữ liệu tốt hơn mô hình tài liệu.

Prisma là ORM hiện đại cho Node.js và TypeScript. Lược đồ dữ liệu được khai báo trong một file `schema.prisma`, từ đó Prisma sinh mã truy vấn có kiểu dữ liệu rõ ràng và công cụ migration. Prisma hỗ trợ truy vấn lồng (include/select), giao dịch và quan hệ nhiều-nhiều, giúp giảm đáng kể lượng mã truy vấn thủ công [10].

## 2.5. Redis

Redis là cơ sở dữ liệu in-memory dạng khoá – giá trị, có tốc độ đọc ghi rất cao và hỗ trợ thời gian sống (TTL) cho từng khoá. Nhờ vậy Redis thường được dùng làm bộ đệm cho dữ liệu ít thay đổi nhưng được đọc nhiều [12].

Trong đề tài, Redis đệm các nhóm dữ liệu sau:

- Chi tiết sản phẩm theo mã định danh, tránh truy vấn lặp lại vào PostgreSQL.
- Danh sách sản phẩm thịnh hành và sản phẩm gợi ý, vốn được tính toán tốn kém.
- Dữ liệu thống kê dùng chung giữa nhiều yêu cầu.

Mỗi khoá đệm có thời gian sống nhất định, khi hết hạn hệ thống tự tính lại và ghi đệm mới, nhờ đó dữ liệu không bị lệch quá lâu so với cơ sở dữ liệu.

## 2.6. Docker và Docker Compose

Docker là nền tảng đóng gói ứng dụng vào container — gói phần mềm nhẹ chứa mã nguồn, runtime, thư viện và biến môi trường cần thiết. Container giúp ứng dụng chạy giống nhau trên máy lập trình viên và trên máy chủ [15].

Docker Compose dùng để mô tả nhiều container trong một file cấu hình duy nhất, định nghĩa mạng nội bộ, cổng, ổ đĩa và thứ tự khởi động. Trong đề tài, Compose mô tả năm dịch vụ: `postgres`, `redis`, `backend`, `ml-service`, `frontend`. Nhờ mạng nội bộ của Compose, các dịch vụ gọi nhau bằng tên dịch vụ thay vì địa chỉ IP, giúp cấu hình không phụ thuộc môi trường.

## 2.7. Hệ thống gợi ý

Hệ thống gợi ý (Recommender System) là lớp phần mềm dự đoán mức độ quan tâm của người dùng đối với các sản phẩm chưa từng tương tác, từ đó sắp xếp và trình bày danh sách phù hợp. Ba họ phương pháp phổ biến:

- **Lọc cộng tác (Collaborative Filtering):** dựa trên ma trận người dùng – sản phẩm, tìm người dùng giống nhau hoặc sản phẩm giống nhau. Hạn chế là gặp khó khăn khi người dùng mới chưa có lịch sử (cold-start).
- **Lọc dựa trên nội dung (Content-based Filtering):** dựa trên thuộc tính sản phẩm và sở thích đã biết của người dùng mà không cần dữ liệu từ người khác.
- **Gợi ý theo phiên (Session-based Recommendation):** chỉ dựa trên chuỗi hành vi trong phiên hiện tại, không cần nhận dạng người dùng. Cách tiếp cận này đặc biệt phù hợp với khách vãng lai (guest) — nhóm chiếm tỷ lệ lớn trên các sàn thương mại điện tử.

Đề tài chọn hướng kết hợp: phân cụm để nắm chân dung khách hàng đã có lịch sử, và gợi ý theo phiên để xử lý cả khách chưa đăng nhập [1].

## 2.8. Phân cụm khách hàng: RFM và K-Means

### 2.8.1. Chỉ số RFM

RFM là phương pháp phân khúc khách hàng dựa trên hành vi mua hàng, gồm ba chỉ số:

- **Recency (R):** số ngày kể từ lần mua gần nhất. Giá trị càng nhỏ nghĩa là khách càng “mới” và còn tương tác.
- **Frequency (F):** số lần mua hàng trong khoảng thời gian khảo sát.
- **Monetary (M):** tổng giá trị chi tiêu.

Ba chỉ số này phản ánh ba khía cạnh khác nhau của giá trị khách hàng: mức độ gắn kết gần đây, mức độ trung thành và mức độ đóng góp doanh thu. RFM có thể kết hợp với K-Means để phân nhóm khách hàng dựa trên lịch sử mua hàng [2].

### 2.8.2. Chuẩn hóa dữ liệu

Ba chỉ số RFM có đơn vị khác nhau (ngày, lần, đồng), nếu đưa thẳng vào K-Means thì chỉ số có biên độ lớn sẽ chi phối khoảng cách. Vì vậy dữ liệu được chuẩn hóa bằng `StandardScaler`: mỗi chỉ số trừ đi giá trị trung bình và chia cho độ lệch chuẩn, đưa các chỉ số về cùng thang đo.

### 2.8.3. Thuật toán K-Means

K-Means chia n điểm dữ liệu thành K cụm sao cho tổng bình phương khoảng cách từ điểm đến tâm cụm là nhỏ nhất:

!cap J = Σ(i=1..K) Σ(x thuộc C_i) ||x − μ_i||²

Thuật toán lặp hai bước: gán mỗi điểm vào tâm cụm gần nhất, sau đó cập nhật tâm cụm bằng trung bình các điểm trong cụm, cho đến khi tâm không đổi hoặc đạt số vòng lặp tối đa. K-Means đơn giản, nhanh và phù hợp với dữ liệu số chiều thấp như RFM [14].

### 2.8.4. Chọn số cụm bằng chỉ số silhouette

Chỉ số silhouette đo mức độ tách biệt của cụm. Với mỗi điểm, gọi a là khoảng cách trung bình tới các điểm cùng cụm và b là khoảng cách trung bình tới các điểm của cụm gần nhất, silhouette của điểm là:

!cap s = (b − a) / max(a, b)

Giá trị s nằm trong khoảng [−1, 1]; càng gần 1 thì điểm càng thuộc đúng cụm của nó. Silhouette trung bình của toàn bộ dữ liệu được dùng để so sánh các giá trị K ứng viên và chọn K tốt nhất. Trong đề tài, hệ thống thử lần lượt các giá trị K trong một khoảng cấu hình được, tính silhouette cho từng phương án rồi chọn phương án có điểm cao nhất.

## 2.9. Gợi ý theo phiên

### 2.9.1. Ma trận đồng xuất hiện (Co-occurrence)

Với mỗi phiên, hệ thống ghi nhận tập sản phẩm khách đã xem. Ma trận đồng xuất hiện đếm số lần hai sản phẩm cùng xuất hiện trong một phiên: C[i][j] = số phiên chứa cả i và j. Khi cần gợi ý, hệ thống lấy các sản phẩm trong phiên hiện tại, tra ma trận để tìm các sản phẩm thường xuất hiện cùng và xếp hạng theo tần suất. Cách này đơn giản, dễ cập nhật tăng dần và cho kết quả khá tốt với dữ liệu vừa phải.

### 2.9.2. Dự đoán chuỗi (Sequence Prediction)

Dự đoán chuỗi mô hình hóa hành vi như một xích Markov bậc một: xác suất sản phẩm tiếp theo phụ thuộc vào sản phẩm vừa xem. Hệ thống đếm chuyển tiếp từ sản phẩm a sang sản phẩm b trên toàn bộ phiên huấn luyện, chuẩn hóa thành xác suất chuyển P(b|a). Khi gợi ý, lấy sản phẩm cuối trong phiên hiện tại làm trạng thái và xếp hạng các sản phẩm có xác suất chuyển cao nhất. Mô hình này nắm được thứ tự hành vi — điều mà ma trận đồng xuất hiện không thể hiện.

### 2.9.3. HSP (Hybrid Session Pattern)

HSP sử dụng xác suất xuất hiện của các chuỗi sản phẩm để xếp hạng gợi ý cho phiên hiện tại. HSP và RIC được đề xuất trong nghiên cứu về gợi ý theo phiên cho thương mại điện tử [1].

### 2.9.4. RIC và hệ số quên

RIC (Recurrent Item Co-occurrence) là phương pháp gợi ý theo item có tính đến thứ tự sản phẩm trong phiên. Trọng số được cập nhật đệ quy theo hệ số α (0 < α < 1):

!cap w_i(t) = α · w_i(t−1) + (1 − α) · c_i(t)

Trong công thức, c_i(t) là tín hiệu đồng xuất hiện của sản phẩm i ở bước hiện tại. α càng lớn thì trọng số cũ được giữ lại nhiều hơn; α càng nhỏ thì tín hiệu hiện tại tác động mạnh hơn [1].

Biến thể **RIC-CIL** bổ sung thông tin phiên hiện tại (current interest list): các sản phẩm đang được xem trong phiên được ưu tiên khi tính điểm, giúp gợi ý bám sát ý định tức thời của khách.

### 2.9.5. Chiến lược kết hợp (hybrid) và fallback

Mỗi phương pháp có điểm mạnh riêng, nên hệ thống cho phép chọn chiến lược và mặc định dùng **hybrid** — trộn kết quả của ma trận đồng xuất hiện với dự đoán chuỗi. Khi không đủ dữ liệu (phiên rỗng, sản phẩm chưa từng xuất hiện), hệ thống trả về danh sách theo độ phổ biến (popularity) để đảm bảo giao diện luôn có gợi ý hiển thị. Tập dữ liệu YOOCHOOSE được giới thiệu trong RecSys Challenge 2015 và có thể dùng làm tham chiếu cho đánh giá ngoại tuyến [4]; phiên bản KhoaLuan hiện sử dụng dữ liệu lượt xem sản phẩm trong bộ dữ liệu dự án.

## 2.10. Xác thực bằng JWT và OAuth 2.0

JWT (JSON Web Token) là định dạng token gồm header, payload và chữ ký. Máy chủ phát hành token sau khi đăng nhập; các yêu cầu sau đó gửi kèm token trong header `Authorization`, máy chủ kiểm tra chữ ký và thời hạn sử dụng.

Đề tài dùng mô hình hai token: **access token** thời hạn ngắn (15 phút) dùng cho mọi yêu cầu nghiệp vụ, và **refresh token** thời hạn dài (30 ngày) chỉ dùng để lấy access token mới. Cách này giảm thiệt hại nếu access token bị lộ, đồng thời vẫn giữ trải nghiệm không phải đăng nhập lại liên tục.

OAuth 2.0 là giao thức ủy quyền cho phép ứng dụng bên thứ ba truy cập tài nguyên của người dùng mà không cần biết mật khẩu. Đề tài tích hợp đăng nhập Google qua Passport.js: người dùng được chuyển hướng sang Google, đồng ý cấp quyền, hệ thống nhận mã uỷ quyền, đổi lấy thông tin hồ sơ và tạo tài khoản nếu chưa tồn tại.

## 2.11. FastAPI

FastAPI là framework Python dùng để xây dựng API, hỗ trợ khai báo kiểu dữ liệu yêu cầu/phản hồi và sinh tài liệu OpenAPI tự động. Trong đề tài, FastAPI cung cấp các endpoint huấn luyện và suy luận của dịch vụ ML [13]. [13]
