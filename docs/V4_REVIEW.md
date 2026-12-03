# Rà soát V4

Bản bổ sung không thay đổi giao diện tương tác hoặc thuật toán cũ. Dùng `python -m experiments.advanced_report` để tạo HTML minh chứng riêng. Các hàm mới trong `mlmath/advanced.py`, kiểm thử trong `tests/test_v4_advanced.py`.

- Ch2: trị riêng tổng quát cho ma trận thực nhỏ bằng đa thức đặc trưng và tìm không gian nhân phức; giới hạn với nghiệm bội và điều kiện số xấu. Kiểm chứng đổi cơ sở bằng BP=S.
- Ch3: quy tắc chuỗi Jg Jf và quy tắc tích đối chiếu sai phân trên ba điểm.
- Ch4: đối chiếu PMF/CDF siêu bội và mô phỏng trung bình tích lũy.
- Ch5: sáu hàm phân loại lồi; Hessian của các hàm cụ thể cung cấp chứng minh, lấy mẫu chỉ minh họa. Gradient ascent qua hàm mục tiêu âm.
- Ch6: độ phủ một/hai phía 10.000 lần lặp, đối chiếu MLE nhiều chiều và categorical.

## Kiểm thử
Môi trường tạo bản bổ sung: 68 passed, 1 skipped (CVXOPT). Người dùng đã có 61 passed với V3 trên Windows. Cần chạy lại trên Windows để xác nhận 69 test.

## Chưa hoàn tất
- Kiểm tra đầu vào, tính ổn định số học toàn diện, tối ưu MLE nhiều chiều bằng số, kiểm chứng trực tiếp hàm CI một phía (mô phỏng V4 dùng công thức vector hóa), kiểm chứng gradient ascent cho log-likelihood.
- Chưa đưa các tính năng mới vào giao diện tương tác, chưa có demo siêu bội tùy chỉnh hoặc đổi cơ sở tùy chỉnh.
- Spec từng hàm, prompt riêng mỗi chương, tài liệu tự học do sinh viên viết, báo cáo PDF tổng hợp, reflection, lịch sử Git và thông tin nhóm. Pilot chạy sau mã nền: không thể sửa lại lịch sử.
