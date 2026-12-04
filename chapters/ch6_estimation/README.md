# Chương 6 — Đặc trưng mẫu – ước lượng

| Tài liệu | Vai trò |
|---|---|
| [Lý thuyết](theory.md) | Công thức và ý nghĩa |
| [Spec](spec.md) | Hợp đồng hàm, oracle |
| [Bài tập](exercises.md) | Hai bài tự đặt và lời giải |
| [Phân tích](analysis.md) | Kết quả và giới hạn |
| [Prompt](prompts.md) | Nhật ký có căn cứ |
| [Vấn đáp](questions.md) | Ôn tập |

Mã dùng chung: `mlmath/ch6.py`, phần bổ sung V4 ở `mlmath/advanced.py`. Từ thư mục gốc chạy `python -m pytest -v`, `python -m experiments.report`, `python -m experiments.advanced_report`. Demo `python -m web.app` rồi mở `http://127.0.0.1:8765/`. Không phải mọi hàm V4 đã có input tương tác.


## Trình tự trình bày khi báo cáo

1. Đọc mục đích, công thức và luồng thực thi trong [theory.md](theory.md).
2. Xác định shape và tham số trong [spec.md](spec.md).
3. Làm bài tính tay trong [exercises.md](exercises.md).
4. Mở minh chứng và diễn giải sai số bằng [analysis.md](analysis.md).
5. Thử dữ liệu thay đổi trên HTML; nếu tính năng chưa tích hợp, dùng báo cáo thực nghiệm và mã Python.
6. Ôn [questions.md](questions.md), khai báo AI theo [prompts.md](prompts.md).
