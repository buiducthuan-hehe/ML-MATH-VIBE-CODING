# Câu hỏi phản biện — Chương 3

## 1. Gradient khác Jacobian?
Gradient của hàm vô hướng; Jacobian chứa đạo hàm từng đầu ra.

## 2. Vì sao h quá nhỏ sai?
Hiệu hai giá trị gần nhau mất chữ số có nghĩa.

## 3. Hessian có ý nghĩa gì?
Độ cong cục bộ; hỗ trợ Newton và kiểm tra lồi.

## 4. Thứ tự quy tắc chuỗi?
Jg tại f(x) nhân Jf; đảo thứ tự thường sai kích thước.

## 5. Gradient checking làm gì?
Đối chiếu công thức giải tích với sai phân, không chứng minh toàn cục.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Gradient số: mục đích và cách chạy là gì?

Tính tốc độ thay đổi hàm vô hướng theo từng biến. `gradient` tạo perturbation cùng shape x, thay từng phần tử, gọi f và chia chênh lệch; không sửa x đầu vào.

**Công thức cần nhớ:** $g_i\approx[f(x+he_i)-f(x)]/h$ (O(h)); trung tâm $[f(x+he_i)-f(x-he_i)]/(2h)$ (O(h²)).

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: f=x² tại x=2, h=0.1: tiến=4.1, trung tâm=4, đạo hàm thật=4.

Đối chiếu đạo hàm giải tích, nhiều h; h quá nhỏ gây triệt tiêu số học. Các bậc sai số giả định hàm đủ trơn.

### M2.1. Jacobian và Hessian: mục đích và cách chạy là gì?

Biểu diễn đạo hàm của hàm vector và độ cong hàm vô hướng. `jacobian` ghép đạo hàm theo từng trục thành cột; `hessian` áp dụng Jacobian lên gradient số.

**Công thức cần nhớ:** $J_{ij}=\partial f_i/\partial x_j$ (m×n); $H_{ij}=\partial^2f/\partial x_i\partial x_j$ (n×n).

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: f(x,y)=(x+y,xy) tại (2,3): J=[[1,1],[3,2]]. Hàm g=x²−2xy+2y² có H=[[2,−2],[−2,4]].

So sánh ma trận giải tích; H đối xứng nếu đạo hàm bậc hai liên tục; hessian số có sai số tích lũy.

### M3.1. Tám công thức đạo hàm: mục đích và cách chạy là gì?

Tạo gradient giải tích để kiểm tra và dùng trong ML. `derivative_cases` tạo 8 bộ hàm, dữ liệu và oracle giải tích; `loss_grad`, `loss_hessian` dùng công thức SSE.

**Công thức cần nhớ:** Xem bảng công thức bên dưới; quy ước gradient vector cột, gradient ma trận cùng shape X.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Với f(x)=xᵀAx, gradient=(A+Aᵀ)x; chỉ rút thành 2Ax khi A đối xứng.

`test_derivatives` so gradient số với giải tích; det dùng det(X)X⁻ᵀ tại X khả nghịch, không áp dụng công thức inverse khi suy biến.

### M4.1. Quy tắc tích và quy tắc chuỗi: mục đích và cách chạy là gì?

Truyền đạo hàm qua các phép hợp và tích. `advanced.chain_product` dựng Jacobian giải tích rồi đối chiếu Jacobian số; kiểm tra tích với u=x², v=exp(x).

**Công thức cần nhớ:** $J_{g\circ f}=J_g(f(x))J_f(x)$; $\nabla(u^Tv)=J_u^Tv+J_v^Tu$.

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: f=(y,z,x), g=(u+w,v−w) cho g∘f=(x+y,z−x); theo đúng công thức trong mã g=(u+w,v−w) và f=(y,z,x), J=[[1,1,0],[−1,0,1]].

Lưu ý thí nghiệm V3 dùng một biến thể g khác nên J trong JSON V3 không nhất thiết giống V4; đọc hàm đang chạy. Không đổi thứ tự tích Jacobian.

### M5.1. Taylor và hàm mất mát: mục đích và cách chạy là gì?

Xấp xỉ hàm quanh một điểm và xây dựng công cụ tối ưu. `taylor` dùng gradient và Hessian số; `loss` tính SSE, `loss_grad` và `loss_hessian` tính giải tích.

**Công thức cần nhớ:** $f(x+d)\approx f(x)+g^Td+\tfrac12d^THd$; $L(w)=\|Xw-y\|^2$, $g=2X^T(Xw-y)$, $H=2X^TX$.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: f=x²+y² tại (1,1), d=(0.1,0.2): bậc 1=2.6, bậc 2=2.65, giá trị thật 2.65.

So sai số khi d giảm; SSE Hessian bán xác định dương, xác định dương khi X đủ hạng cột.
