# CHƯƠNG 7. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN TIẾP

## 7.1. Tổng kết kết quả đạt được

Dự án đã xây dựng một nền tảng thương mại điện tử đa người bán với ba nhóm vai trò chính: khách hàng, đối tác kinh doanh và quản trị viên. Các kết quả nổi bật gồm:

- **Tổ chức hệ thống:** ứng dụng gồm giao diện React, API nghiệp vụ Node.js/Express, dịch vụ ML Python/FastAPI, PostgreSQL và Redis; Docker Compose quản lý năm dịch vụ triển khai.
- **Nghiệp vụ marketplace:** hỗ trợ tài khoản và phân quyền, duyệt đối tác, danh mục và sản phẩm, biến thể sản phẩm, giỏ hàng, đơn hàng, khuyến mãi, đánh giá, chat, theo dõi cửa hàng, thông báo, yêu cầu hoàn tiền và báo cáo vi phạm.
- **Thanh toán:** backend có luồng tạo yêu cầu thanh toán VNPay/MoMo, xử lý callback/IPN và cập nhật trạng thái giao dịch; hoạt động trên môi trường thật phụ thuộc cấu hình tài khoản cổng thanh toán.
- **Cá nhân hóa:** cung cấp phân cụm khách hàng dựa trên RFM và K-Means, cùng gợi ý theo phiên với các chiến lược co-occurrence, sequence, HSP, RIC, RIC-CIL và popularity.
- **Dữ liệu minh họa:** bộ dữ liệu seed trong tài liệu dự án gồm 24 người dùng, 101 sản phẩm và 51 đơn hàng, phục vụ trình diễn và kiểm thử các luồng chính.
- **Giao diện theo vai trò:** trang khách hàng tập trung vào tìm kiếm và mua sắm; trang đối tác hỗ trợ vận hành gian hàng; trang quản trị hỗ trợ quản lý nền tảng và theo dõi các chức năng ML.

## 7.2. Hạn chế của dự án

- **Đánh giá chất lượng gợi ý:** dữ liệu minh họa chưa đủ lớn để kết luận về hiệu quả trên người dùng thực; cần bổ sung đánh giá định lượng như Precision@K, Recall@K, MRR hoặc NDCG trên tập dữ liệu phù hợp.
- **Mô hình gợi ý:** các chiến lược hiện tại dựa trên thống kê hành vi và chuỗi phiên; cần kiểm tra thêm độ ổn định khi dữ liệu thưa hoặc có nhiều sản phẩm mới.
- **Thanh toán và hoàn tiền:** API đã có luồng tạo thanh toán và nhận kết quả từ VNPay/MoMo, nhưng mức độ vận hành phụ thuộc cấu hình môi trường và việc kiểm thử với tài khoản cổng thanh toán. Quy trình hoàn tiền trong hệ thống chưa tự động thực hiện lệnh hoàn qua cổng.
- **Vận hành:** triển khai Docker Compose phù hợp cho môi trường phát triển và trình diễn; hệ thống chưa được trang bị đầy đủ CI/CD, sao lưu tự động, giám sát và cảnh báo cho môi trường sản xuất.
- **Quy mô dữ liệu:** dữ liệu seed chỉ phục vụ kiểm thử, chưa đại diện cho lưu lượng và khối lượng giao dịch của một sàn đang vận hành.
- **Giao vận:** hệ thống chưa tích hợp đơn vị vận chuyển để tạo vận đơn và đồng bộ trạng thái giao hàng từ bên thứ ba.

## 7.3. Hướng phát triển tiếp theo

### 7.3.1. Nâng cao mô hình gợi ý
- Thu thập dữ liệu hành vi thực có sự đồng ý phù hợp và đánh giá mô hình bằng các chỉ số xếp hạng.
- So sánh các chiến lược hiện có qua kiểm thử ngoại tuyến và thử nghiệm A/B khi đủ điều kiện.
- Nghiên cứu kết hợp nội dung sản phẩm, lịch sử mua hàng và hành vi phiên để giảm ảnh hưởng của tình trạng cold-start.

### 7.3.2. Hoàn thiện chức năng sản xuất
- Kiểm thử VNPay/MoMo trên sandbox và môi trường được cấp phép; hoàn thiện đối soát, xử lý giao dịch lặp và quy trình hoàn tiền.
- Bổ sung CI/CD, sao lưu dữ liệu, quản lý bí mật và quy trình khôi phục khi dịch vụ gặp sự cố.
- Tích hợp giám sát sức khỏe dịch vụ và cảnh báo khi API, cơ sở dữ liệu hoặc dịch vụ ML không sẵn sàng.

### 7.3.3. Mở rộng quy mô dữ liệu
- Bổ sung dữ liệu thử nghiệm có kiểm soát để kiểm tra tải và chất lượng truy vấn.
- Tối ưu chỉ mục, phân trang, cache và chính sách lưu trữ lịch sử tương tác.
- Theo dõi phiên bản mô hình và lưu kết quả gợi ý để phục vụ đánh giá theo thời gian.

### 7.3.4. Mở rộng giao diện
- Nghiên cứu ứng dụng di động bằng React Native sau khi các luồng trên web ổn định [9].
- Cải thiện khả năng tiếp cận, tối ưu thao tác trên thiết bị di động và bổ sung đa ngôn ngữ khi cần.

### 7.3.5. Phát triển hệ sinh thái đối tác
- Thử nghiệm với các cửa hàng thuộc nhiều ngành hàng và thu thập phản hồi vận hành.
- Xây dựng tài liệu hướng dẫn, quy trình hỗ trợ và chính sách dịch vụ rõ ràng cho đối tác.
- Chỉ mở rộng các gói trả phí khi có dữ liệu chứng minh giá trị mà nền tảng mang lại.

### 7.3.6. Trợ lý hội thoại dựa trên tài liệu
- Nếu mở rộng sang trợ lý AI, nghiên cứu kiến trúc Retrieval-Augmented Generation (RAG) để truy xuất chính sách, thông tin sản phẩm và nội dung cửa hàng trước khi sinh câu trả lời. Đây là hướng phát triển, chưa thuộc phạm vi chức năng đã xác nhận của phiên bản hiện tại [3].

## 7.4. Kết luận chung

Đề tài đã xây dựng được nền tảng thương mại điện tử đa người bán với các chức năng dành cho khách hàng, đối tác kinh doanh và quản trị viên, đồng thời tích hợp dịch vụ gợi ý sản phẩm dựa trên phân cụm khách hàng và hành vi theo phiên. Kiến trúc tách biệt giao diện, API, dịch vụ ML và các thành phần dữ liệu giúp hệ thống có thể tiếp tục hoàn thiện theo từng module. Kết quả hiện tại phù hợp cho mục tiêu học tập, trình diễn và kiểm thử; trước khi vận hành thương mại cần tiếp tục đánh giá trên dữ liệu thực, kiểm thử các tích hợp thanh toán và hoàn thiện các yêu cầu vận hành sản xuất.
