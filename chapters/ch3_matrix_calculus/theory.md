# Chương 3 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch3.py`](../../mlmath/ch3.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Gradient số

**Mục đích:** Tính tốc độ thay đổi hàm vô hướng theo từng biến.

**Cơ sở toán học:** $g_i\approx[f(x+he_i)-f(x)]/h$ (O(h)); trung tâm $[f(x+he_i)-f(x-he_i)]/(2h)$ (O(h²)).

**Luồng thực thi:** `gradient` tạo perturbation cùng shape x, thay từng phần tử, gọi f và chia chênh lệch; không sửa x đầu vào.

**Ví dụ tính tay:** f=x² tại x=2, h=0.1: tiến=4.1, trung tâm=4, đạo hàm thật=4.

**Kiểm chứng và giới hạn:** Đối chiếu đạo hàm giải tích, nhiều h; h quá nhỏ gây triệt tiêu số học. Các bậc sai số giả định hàm đủ trơn.



## 2. Jacobian và Hessian

**Mục đích:** Biểu diễn đạo hàm của hàm vector và độ cong hàm vô hướng.

**Cơ sở toán học:** $J_{ij}=\partial f_i/\partial x_j$ (m×n); $H_{ij}=\partial^2f/\partial x_i\partial x_j$ (n×n).

**Luồng thực thi:** `jacobian` ghép đạo hàm theo từng trục thành cột; `hessian` áp dụng Jacobian lên gradient số.

**Ví dụ tính tay:** f(x,y)=(x+y,xy) tại (2,3): J=[[1,1],[3,2]]. Hàm g=x²−2xy+2y² có H=[[2,−2],[−2,4]].

**Kiểm chứng và giới hạn:** So sánh ma trận giải tích; H đối xứng nếu đạo hàm bậc hai liên tục; hessian số có sai số tích lũy.



## 3. Tám công thức đạo hàm

**Mục đích:** Tạo gradient giải tích để kiểm tra và dùng trong ML.

**Cơ sở toán học:** Xem bảng công thức bên dưới; quy ước gradient vector cột, gradient ma trận cùng shape X.

**Luồng thực thi:** `derivative_cases` tạo 8 bộ hàm, dữ liệu và oracle giải tích; `loss_grad`, `loss_hessian` dùng công thức SSE.

**Ví dụ tính tay:** Với f(x)=xᵀAx, gradient=(A+Aᵀ)x; chỉ rút thành 2Ax khi A đối xứng.

**Kiểm chứng và giới hạn:** `test_derivatives` so gradient số với giải tích; det dùng det(X)X⁻ᵀ tại X khả nghịch, không áp dụng công thức inverse khi suy biến.



## 4. Quy tắc tích và quy tắc chuỗi

**Mục đích:** Truyền đạo hàm qua các phép hợp và tích.

**Cơ sở toán học:** $J_{g\circ f}=J_g(f(x))J_f(x)$; $\nabla(u^Tv)=J_u^Tv+J_v^Tu$.

**Luồng thực thi:** `advanced.chain_product` dựng Jacobian giải tích rồi đối chiếu Jacobian số; kiểm tra tích với u=x², v=exp(x).

**Ví dụ tính tay:** f=(y,z,x), g=(u+w,v−w) cho g∘f=(x+y,z−x), J=[[1,1,0],[−1,0,1]].

**Kiểm chứng và giới hạn:** Lưu ý thí nghiệm V3 dùng một biến thể g khác nên J trong JSON V3 không nhất thiết giống V4; đọc hàm đang chạy. Không đổi thứ tự tích Jacobian.



## 5. Taylor và hàm mất mát

**Mục đích:** Xấp xỉ hàm quanh một điểm và xây dựng công cụ tối ưu.

**Cơ sở toán học:** $f(x+d)\approx f(x)+g^Td+\tfrac12d^THd$; $L(w)=\|Xw-y\|^2$, $g=2X^T(Xw-y)$, $H=2X^TX$.

**Luồng thực thi:** `taylor` dùng gradient và Hessian số; `loss` tính SSE, `loss_grad` và `loss_hessian` tính giải tích.

**Ví dụ tính tay:** f=x²+y² tại (1,1), d=(0.1,0.2): bậc 1=2.6, bậc 2=2.65, giá trị thật 2.65.

**Kiểm chứng và giới hạn:** So sai số khi d giảm; SSE Hessian bán xác định dương, xác định dương khi X đủ hạng cột.



## Bảng tám công thức được kiểm thử

| Hàm vô hướng | Gradient | Kích thước |
|---|---|---|
| $a^Tx$ | $a$ | n |
| $x^TAx$ | $(A+A^T)x$ | n |
| $\|Ax-b\|^2$ | $2A^T(Ax-b)$ | n |
| $\operatorname{tr}(AX)$ | $A^T$ | như X |
| $\operatorname{tr}(X^TAX)$ | $(A+A^T)X$ | như X |
| $a^TXb$ | $ab^T$ | như X |
| $\|X\|_F^2$ | $2X$ | như X |
| $\det X$ | $(\det X)X^{-T}$ khi khả nghịch | n×n |



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
