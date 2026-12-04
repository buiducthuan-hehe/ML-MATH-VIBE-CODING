# Rà soát trường hợp biên – sau V6

Yêu cầu thực tế của người dùng: “tiếp”, trong ngữ cảnh hoàn thiện REPORT.md, prompt log, tự học và kiểm thử cuối. Đây là một yêu cầu chung, không phải sáu prompt độc lập. Công cụ: ChatGPT GPT-6.2. Các kết quả dưới đây được thực thi trên bản ghép từ các ZIP V2–V6, không phải trên máy Windows của sinh viên.

| Chương | Đầu vào kiểm tra | Kết quả trước sửa | Kỳ vọng độc lập | Thay đổi |
|---|---|---|---|---|
| 1 | matrix([1,2]) | AssertionError | ValueError cho đầu vào không phải ma trận; assert có thể bị vô hiệu hóa | Kiểm tra ndim tường minh |
| 2 | norms([1,2],p=0) | ZeroDivisionError | Từ chối p ngoài miền chuẩn hữu hạn p ≥ 1 | Kiểm tra p; chuẩn vô cực vẫn có trường maximum |
| 3 | gradient(sum(x²),[1,2],h=0) | [nan,nan] | Từ chối bước sai phân bằng 0 | Kiểm tra h hữu hạn, dương |
| 4 | sample('hypergeometric',100,N=10,K=2,m=3) | Có giá trị 3, ngoài miền hỗ trợ | 0 ≤ X ≤ 2; E[X]=3×2/10=0.6 | Tách nhánh lấy mẫu siêu bội bằng bộ sinh NumPy, không thay hàm PMF/CDF tự cài |
| 5 | optimize(...,mode='typo') | Chạy như bước cố định | Từ chối tên chế độ không hợp lệ | Kiểm tra mode |
| 6 | stats([1]) | Phương sai hiệu chỉnh NaN | Thống kê gộp có phương sai hiệu chỉnh cần tổng tần số > 1 | Kiểm tra dữ liệu và tần số; từ chối mẫu đơn |

## Kiểm chứng sau sửa

`python -m pytest tests -q`: **74 passed, 1 skipped in 2.92s** (môi trường tạo bản vá, thiếu CVXOPT). Sáu test bổ sung tại `tests/test_final_edges.py`. Trường hợp siêu bội dùng 20.000 mẫu, kiểm tra miền hỗ trợ và kỳ vọng bằng SciPy. Các test khác kiểm tra ngoại lệ ValueError theo hợp đồng hàm. Kỳ vọng Windows với CVXOPT: 75 passed, cần chạy lại để xác nhận.

## Bài học và giới hạn

Test dữ liệu mẫu không đủ để phát hiện mọi lỗi. Cần kiểm tra tham số không hợp lệ, miền hỗ trợ và các trường hợp mẫu nhỏ. Bản vá không giải quyết toàn bộ vấn đề ổn định số học, không thêm giao diện tương tác cho mọi hàm, không hoàn thành yêu cầu hai prompt thực tế mỗi chương. Sinh viên cần tự đọc mã, xác nhận kết quả và ghi phản tư bằng lời của mình.

## Trước khi nộp

- [ ] Ghi nhật ký prompt thực tế theo từng chương, có câu trả lời chưa tốt thực sự và kết quả kiểm chứng; không dựng lại lịch sử.
- [ ] Viết selfstudy.md của Chương 4 (1–2 trang và 3–5 câu hỏi có đáp án) bằng lời sinh viên.
- [ ] Điền tên nhóm, thành viên, tỷ lệ tham gia thực tế; xác nhận cách tính tỷ lệ với thầy.
- [ ] Xác nhận thầy có chấp nhận REPORT.md thay PDF không; đề gốc vẫn yêu cầu PDF tổng hợp và reflection.pdf.
- [ ] Chạy lại kiểm thử, cập nhật số liệu trong REPORT.md và kiểm tra web.
