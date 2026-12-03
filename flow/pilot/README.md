# Pilot đề xuất để sinh viên thực hiện và ghi log thật
A=[[1,2],[3,4]], B=[[2,0],[1,2]]. Oracle tính tay [[4,4],[10,8]]. Dùng mlmath.ch1.multiply, so sánh với oracle và NumPy. Thử B sai shape. Chạy python -m pytest tests/test_math.py -q. Ghi lại prompt, output, sửa lỗi nếu có; chưa được coi là pilot 9 bước đã hoàn tất trước phần B.

## Pilot đã thực thi ở bản V3
1. Spec: hai ma trận 2×2, phép nhân theo tổng tích; sai kích thước phải báo ValueError.
2. Oracle trước khi chạy: [[4,4],[10,8]] tính tay và NumPy @.
3. Prompt thực tế: yêu cầu chung nâng cấp dự án (xem PROMPT_LOG.md), không có prompt riêng trước mã nền.
4. Mã pilot.py gọi hàm multiply hiện hữu; không viết lại thuật toán.
5. Đọc mã: vòng i chọn hàng, j chọn cột, k cộng tích; cần sinh viên tự giải thích.
6. Chạy `python -m flow.pilot.pilot`, kết quả outputs/pilot.json.
7. Không phát sinh lỗi trong pilot, kiểm tra biên sai shape thành công.
8. Bổ sung test_pilot và hướng dẫn tái lập.
9. Phản tư: oracle độc lập có ích; pilot này diễn ra muộn, không đáp ứng thứ tự ban đầu của đề.
