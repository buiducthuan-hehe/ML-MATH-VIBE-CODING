# Phân tích – Giải tích ma trận

## Mục tiêu và phương pháp
Sai phân tiến có sai số cắt cụt O(h), trung tâm O(h²) với hàm đủ trơn; h quá nhỏ làm tăng sai số làm tròn. Taylor bậc hai dùng Hessian. SSE có gradient 2Xᵀ(Xw-y), Hessian 2XᵀX.

## Dữ liệu và kết quả
f(x,y)=exp(x)+y³ tại (0.4,0.6); Hessian=diag(exp(0.4),3.6).
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9], w=[0,0]; gradient SSE=[-48,-140].

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 5.02e-09 | PASS |
| ml | 0 | PASS |
| chain | 6.55e-12 | PASS |
| product | 9.98e-11 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch3_delta.png)

## Phản biện
Vì sao không đảo thứ tự nhân trong quy tắc chuỗi? Nhân ma trận không giao hoán; kích thước Jacobian quyết định thứ tự.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.
