# Phân tích – Tối ưu hóa

## Mục tiêu và phương pháp
GD đi ngược gradient, Newton dùng Hessian; backtracking giảm bước khi điều kiện Armijo không thỏa. Newton đạt nghiệm trong một bước ở ví dụ toàn phương, không phải mọi bài. Vận tải dùng biến giả và đối ngẫu kiểm tra tối ưu; QP dùng CVXOPT khi có.

## Dữ liệu và kết quả
Max 3x+2y với x+y≤4, 2x+y≤5, x,y≥0. Thêm hai biến dư; nghiệm [1,3,0,0], giá trị max=9.
Logistic L2 trên X=[[1,1],[1,2],[1,3],[1,4]], y=[0,0,1,1], lambda=0.1; đối chiếu scipy.optimize.minimize.

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 0 | PASS |
| slide_transport | 0 | PASS |
| ml | 4.32e-09 | PASS |
| lagrange | 4.44e-16 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch5_contours.png)

## Phản biện
Hàm lồi có mọi cực tiểu địa phương là toàn cục. Newton tốn chi phí tính và giải hệ Hessian.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.
