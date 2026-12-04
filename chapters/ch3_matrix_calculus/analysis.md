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


## Diễn giải khi báo cáo
Gradient=(exp(0.4),1.08), Hessian chéo (exp(0.4),3.6); đạo hàm chéo bằng 0. Tại w=0, phần dư −y; 2Xᵀ(−y)=(-48,-140); Hessian=2XᵀX.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.


## Phân tích hình ảnh và kết quả thực tế

### Đọc biểu đồ đạo hàm và Taylor
Tại h=0.1, sai số norm gradient tiến khoảng 0.2051, trung tâm 0.01030. Tại h=10⁻⁵, lần lượt khoảng 1.95×10⁻⁵ và 1.00×10⁻¹⁰. Khi h=10⁻¹⁰, cả hai khoảng 5.92×10⁻⁷ do làm tròn. Không chọn h càng nhỏ càng tốt. Biểu đồ Taylor kiểm tra sai số giữa giá trị xấp xỉ và f thật khi điểm tiến gần tâm.

![Taylor bậc 1 và 2](../../outputs/evidence/ch3_taylor.png)

V4 kiểm tra quy tắc chuỗi bằng tích hai Jacobian thật và gradient tích hai hàm vector. Kết quả V3 ở bảng trên dùng ví dụ khác; không trộn hai ma trận oracle.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.
