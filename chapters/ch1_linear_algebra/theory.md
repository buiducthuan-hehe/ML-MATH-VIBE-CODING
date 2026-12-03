# Cơ sở toán học — Chương 1

Ma trận A∈R^{m×n}; tích AB chỉ tồn tại khi số cột A bằng số hàng B: $c_{ij}=\sum_k a_{ik}b_{kj}$. Chuyển vị đổi hàng/cột; Hermitian thỏa $A=A^H$.

Định thức Laplace: $\det A=\sum_j(-1)^{1+j}a_{1j}\det M_{1j}$. Khử hàng: đổi hai hàng đổi dấu, cộng bội hàng không đổi định thức; tích đường chéo ma trận tam giác cho định thức. Laplace có tăng trưởng giai thừa, khử Gauss O(n³).

RREF chọn pivot, chuẩn hóa hàng rồi khử các hàng còn lại. Hạng là số pivot. Gauss–Jordan biến đổi [A∣I] thành [I|A⁻¹] nếu khả nghịch; phụ hợp dùng $A^{-1}=\operatorname{adj}(A)/\det A$. Trong ML, nghiệm OLS thỏa $X^TXw=X^Ty$ khi X hạng cột đầy đủ.

## Liên kết mã
[`mlmath/ch1.py`](../../mlmath/ch1.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
