# Đối chiếu đề bài — V5.1

Căn cứ: tài liệu “Bài tập lớn: Lập trình Phương pháp toán cho Máy học bằng Python với Vibe Coding”, mục 3–7. Đây là bảng rà soát sau khi có mã, không thay thế đặc tả trước khi sinh mã.

| Yêu cầu | Minh chứng hiện có | Điểm cần hoàn tất |
|---|---|---|
| A1–A6: flow, rules, 4 template, checklist, môi trường, ≥6 rủi ro | `flow/`, `requirements.txt` | Sinh viên đọc và giải thích cổng chất lượng |
| A7: pilot trước B | `flow/pilot/`, `outputs/pilot.json` | Pilot chạy sau mã nền; không thể tuyên bố tuân thủ thứ tự ban đầu |
| B1: phép toán, nhận dạng, det, rank, inverse | `mlmath/ch1.py`, benchmark, tests | Dung sai tuyệt đối, đầu vào chưa được validate toàn diện |
| B2: cơ sở, chuẩn, đổi cơ sở, Gram, Im/Ker, trị riêng, Cholesky | `ch2.py`, `advanced.py`, unit balls | Đổi cơ sở tùy chỉnh chưa đầy đủ trên HTML; ánh xạ từ công thức cần dựng ma trận thủ công; trị riêng tổng quát có giới hạn |
| B3: gradient, J/H, 8 công thức, tích/chuỗi, Taylor | `ch3.py`, `advanced.py`, delta và Taylor PNG | Đạo hàm det tại suy biến chưa bao phủ |
| B4: xác suất, phân phối, mô phỏng, vector, chuẩn đa chiều | `ch4.py`, V3/V4 | Tự học 1–2 trang + 3–5 câu hỏi do sinh viên tự viết; kiểm tra tham số; siêu bội chưa tương tác đầy đủ |
| B5: 6 hàm lồi, ≥2 LP, GD/Newton, Lagrange, QP | `ch5.py`, `advanced.py`, 5A/5B, contours | Kiểm tra hội tụ và GUI nâng cao; hai LP có ví dụ tối ưu 2 biến và vận tải, cần xác nhận mô hình 2 biến được thầy chấp nhận là bài thực tế |
| B6: mẫu, CI, OLS, MLE, MAP | `ch6.py`, `advanced.py`, MAP và coverage | Độ phủ vector hóa; MLE nhiều chiều/categorical chưa tối ưu số độc lập; kiểm chứng biên còn thiếu |
| Mỗi chương: 2 bài tự đặt, spec, test, phân tích | `chapters/`, `experiments/`, `tests/` | Mã/test dùng chung; spec được mở rộng sau khi có mã |
| Mỗi chương: ≥2 prompt, ≥1 chưa tốt | `PROMPT_LOG.md`, `prompts.md` | **Chưa đủ**; không biến yêu cầu chung thành prompt riêng hoặc bịa lỗi |
| C1: pipeline tùy chọn | `integration/demo.py`, web mục Pipeline | Dữ liệu tổng hợp nhỏ; không suy rộng |
| C2: phản tư 3–4 trang | Log hiện có | Chưa có PDF; cần thống kê thật, 5 lỗi thực tế, bài học |
| C3: vấn đáp có thể | `questions.md` | Sinh viên tự giải thích và sửa code được |
| Nộp: Git + PDF ≤30 trang + tỷ lệ tham gia | Git đã push V4/V5 theo ảnh người dùng | PDF, thông tin nhóm, tỷ lệ và đăng ký chưa hoàn tất |

## Kiểm thử đã xác nhận
Windows V4: 69 passed trong 2.25s, không skip (log người dùng). V5.1 chỉ sửa Markdown, không thêm test hoặc tuyên bố tăng độ phủ. Cần chạy lại sau cập nhật nếu muốn xác nhận trạng thái tại máy.

## Tính trung thực
Không tái tạo lịch sử commit, prompt hoặc thống kê AI không có căn cứ. Các phân tích và ví dụ bổ sung do AI hỗ trợ, sinh viên cần đọc lại. V5.1 không thay thế yêu cầu tự học và phản tư cá nhân.
