# V6 — Trang chủ thống nhất

Chạy từ thư mục gốc: `python -m web.app`, mở `http://127.0.0.1:8765/`.

- `/`: trang chủ, các hình chủ đề là minh họa, không phải số liệu đo.
- `/demo?chapter=1` (các mã 1,2,3,4,5,5a,5b,6,7): demo Python tương tác, bấm Tính toán sau khi nhập.
- `/pilot`: phép nhân ma trận 2×2, đối chiếu NumPy, hiển thị từng tích vô hướng.
- `/evidence`, `/advanced`: báo cáo HTML kết quả đã lưu; chạy lại `python -m experiments.report` và `python -m experiments.advanced_report` để cập nhật.
- `/tests`: nhật ký pytest mới nhất theo thời điểm sửa file. Số test trên trang chủ đọc từ log, không phải chạy test trực tiếp.

Kiểm chứng trong môi trường tạo bản vá: 68 passed, 1 skipped (thiếu CVXOPT), 8 route GET và 10 POST (9 demo + Pilot) trả HTTP 200; Pilot sai số 0. JavaScript qua node --check. Chưa kiểm tra giao diện thực tế trên trình duyệt Windows. Không sửa thư viện mlmath. Báo cáo nâng cao vẫn là ảnh chụp kết quả thực nghiệm, chưa cung cấp điều khiển tương tác riêng cho mọi hàm V4. Các yêu cầu về nhật ký prompt, tự học và PDF vẫn chưa hoàn tất.
