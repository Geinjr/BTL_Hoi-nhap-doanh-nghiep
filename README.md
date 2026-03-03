TÀI LIỆU KỸ THUẬT: MODULE QUẢN LÝ DỰ ÁN TÍCH HỢP AI (GEMINI)
1. Tổng quan hệ thống
Module được xây dựng trên nền tảng Odoo 15, mở rộng từ module project tiêu chuẩn để tạo ra một hệ sinh thái quản lý công việc thông minh. Hệ thống sử dụng mô hình ngôn ngữ lớn (LLM) Gemini 1.5 Flash của Google để phân tích dữ liệu thời gian thực và hỗ trợ ra quyết định.

2. Các thành phần công nghệ chính
Backend: Python (Odoo ORM) xử lý logic nghiệp vụ và tính toán tiến độ.

AI Engine: Google Gemini API thông qua giao thức RESTful API (thư viện requests).

Frontend: XML/QWeb với tích hợp Bootstrap để xây dựng Dashboard động và các Widget trực quan (gauge, badge, priority).

Database: PostgreSQL quản lý dữ liệu dự án, nhiệm vụ và checklist chi tiết.

3. Cơ chế hoạt động cốt lõi
A. Luồng AI Phân tích & Nhắc nhở (Action Ask AI)
Thu thập dữ liệu: Hệ thống quét toàn bộ Checklist, trạng thái hoàn thành (is_done) và hạn chót (date_deadline) của nhiệm vụ hiện tại.

Kỹ thuật Prompt Engineering: Dữ liệu được cấu trúc thành một Prompt chuyên biệt, yêu cầu AI đóng vai trò quản lý dự án để phân tích rủi ro và hiến kế xử lý.

Xử lý phản hồi: Kết quả từ AI được lọc bỏ các ký tự Markdown thừa và ghi trực tiếp vào trường ai_status_report bằng phương thức write() để cập nhật giao diện ngay lập tức mà không cần tải lại trang.

B. Luồng AI Tự động sinh Checklist (AI Generation)
Phân tích ngữ nghĩa: Dựa vào tên nhiệm vụ chính (task.name), AI phân rã thành các bước thực hiện nhỏ hơn (Sub-tasks).

Khởi tạo dữ liệu: Hệ thống tự động khởi tạo (Create) các bản ghi mới trong model project.task.checklist, liên kết trực tiếp với nhiệm vụ chính thông qua quan hệ Many2one.

C. Cơ chế Cảnh báo Rủi ro (Risk Calculation)
Hệ thống sử dụng các hàm tính toán (compute methods) để đo lường khoảng cách thời gian giữa ngày hiện tại và hạn chót gần nhất (days_left).

Dữ liệu này được chuyển đổi thành các trạng thái rủi ro (priority_status) để kích hoạt các cảnh báo màu sắc (Đỏ: Quá hạn, Vàng: Cận hạn) trên giao diện Dashboard.

4. Giá trị thực tiễn của Module
Tối ưu hóa thời gian: Giảm 80% thời gian lập kế hoạch nhờ tính năng tự sinh checklist.

Minh bạch rủi ro: Hệ thống cảnh báo trực quan giúp người quản lý phát hiện các điểm nghẽn tiến độ ngay lập tức.

Tương tác thông minh: Xóa bỏ rào cản giữa dữ liệu khô khan và ngôn ngữ tự nhiên thông qua các báo cáo tổng hợp từ AI.
