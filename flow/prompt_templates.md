# Bốn mẫu prompt (mẫu, không phải lịch sử)
1. Sinh hàm: Với công thức [F], input [shape], output [shape], chỉ dùng [thư viện], viết thuật toán từng bước, type hint/docstring và 5 test gồm 2 biên; oracle [O].
2. Giải thích: Giải thích từng khối của [code], liên hệ [F], chỉ rõ kích thước và sai số, cho ví dụ tính tay.
3. Gỡ lỗi: Với input [X], lỗi [trace], kỳ vọng [Y], tìm nguyên nhân, sửa tối thiểu và thêm regression test độc lập.
4. Tái cấu trúc: Giữ API và kết quả của [code], phân tích độ phức tạp, cải thiện tên/docstring, chạy lại test và so sánh trước/sau.
