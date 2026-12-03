# ML Math Vibe Coding
Project Python cho 6 chương Phương pháp toán cho Máy học, kèm HTML tương tác qua HTTP API nội bộ. Dữ liệu mẫu tổng hợp, không phải dữ liệu thực tế thu thập.
## Chạy trên Windows PowerShell (ở thư mục project)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -v
python -m web.app
```
Mở http://127.0.0.1:8765/. Chọn chương, sửa số rồi bấm Tính toán. Ctrl+C để dừng server. Không cần Flask, internet hoặc CDN khi demo.
## Cấu trúc
`mlmath/`: thuật toán chung; `web/`: HTML và API; `tests/`: kiểm thử; `outputs/`: kết quả chạy thực tế; `flow/`: tài liệu A; `chapters/`: đặc tả và bài tập; `PROMPT_LOG.md`: nhật ký ban đầu.
## Trạng thái
Bản khởi đầu có chức năng thực thi, chưa đáp ứng toàn bộ đề. Xem docs/GAPS.md. Không báo cáo đã hoàn tất các mục chưa được kiểm chứng. QP cần cvxopt. Demo pipeline chỉ dùng dữ liệu nhỏ tổng hợp; accuracy không đại diện thực tế. Các phép kiểm tra tính lồi lấy mẫu không phải chứng minh toàn cục.

## Minh chứng V3
```powershell
python -m flow.pilot.pilot
python -m experiments.evidence
python -m pytest -v
```
Mỗi chương có `exercises.md` và phân tích kết quả; biểu đồ PNG ở `outputs/evidence/`. Kết quả là dữ liệu tổng hợp tái lập với seed 42. Xem `docs/GAPS.md` trước khi nộp.


## V4–V5: Hồ sơ báo cáo
- [Trạng thái và giới hạn V5](docs/V5_STATUS.md).
- [Chương 1](chapters/ch1_linear_algebra/README.md)
- [Chương 2](chapters/ch2_vector_spaces/README.md)
- [Chương 3](chapters/ch3_matrix_calculus/README.md)
- [Chương 4](chapters/ch4_probability/README.md)
- [Chương 5](chapters/ch5_optimization/README.md)
- [Chương 6](chapters/ch6_estimation/README.md)

```powershell
python -m experiments.report
python -m experiments.advanced_report
Start-Process .\outputs\evidence_report.html
Start-Process .\outputs\advanced_evidence.html
```
Windows V4 đã đạt 69 passed theo log người dùng; tài liệu V5 không thay mã. Chưa phải bản nộp hoàn chỉnh.

## V5.1 — Tài liệu chi tiết

Mỗi chương có giải thích công thức, luồng thực thi, ví dụ tính tay, Oracle, giới hạn, phân tích hình ảnh và vấn đáp. [Đối chiếu từng yêu cầu của thầy](docs/V5_1_REQUIREMENTS.md). V5.1 không thay đổi mã Python hoặc HTML; các mục chưa đáp ứng vẫn được đánh dấu.
