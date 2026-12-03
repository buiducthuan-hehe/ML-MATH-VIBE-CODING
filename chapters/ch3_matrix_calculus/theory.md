# Cơ sở toán học — Chương 3

Gradient chứa đạo hàm riêng; Jacobian của f:Rⁿ→Rᵐ có kích thước m×n; Hessian n×n chứa đạo hàm riêng bậc hai. Sai phân tiến $(f(x+h e_i)-f(x))/h$ có sai số O(h), trung tâm $(f(x+h e_i)-f(x-h e_i))/(2h)$ có sai số O(h²) với hàm đủ trơn. h quá nhỏ gây triệt tiêu số học.

Quy tắc chuỗi $J_{g\circ f}=J_gJ_f$; quy tắc tích $\nabla(u^Tv)=J_u^Tv+J_v^Tu$. Taylor bậc 2: $f(x+d)\approx f(x)+g^Td+\frac12d^THd$.

Tám đạo hàm: aᵀx → a; xᵀAx → (A+Aᵀ)x; ‖Ax−b‖² → 2Aᵀ(Ax−b); tr(AX) → Aᵀ; tr(XᵀAX) → (A+Aᵀ)X; aᵀXb → abᵀ; ‖X‖²_F → 2X; det X → det(X)X⁻ᵀ (X khả nghịch). SSE gradient và Hessian dùng lại cho tối ưu.

## Liên kết mã
[`mlmath/ch3.py`](../../mlmath/ch3.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
