# Chương 2 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch2.py`](../../mlmath/ch2.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Hệ sinh, cơ sở, số chiều

**Mục đích:** Tách các hướng độc lập khỏi hệ vector.

**Cơ sở toán học:** Hệ cột độc lập khi rank bằng số cột; cơ sở là hệ độc lập sinh cùng không gian. dim Im(A)=rank(A).

**Luồng thực thi:** `basis` dùng cột pivot từ RREF nhưng lấy cột của ma trận ban đầu; không lấy cột RREF làm cơ sở ảnh.

**Ví dụ tính tay:** v1=(1,0), v2=(0,1), v3=(1,1) có v3=v1+v2; cơ sở v1,v2 và số chiều 2.

**Kiểm chứng và giới hạn:** Đối chiếu rank, khả năng biểu diễn mọi cột; dung sai pivot ảnh hưởng kết luận.



## 2. Chuẩn và tích vô hướng

**Mục đích:** Đo độ dài, khoảng cách, độ lớn sai số.

**Cơ sở toán học:** $\|x\|_p=(\sum_i|x_i|^p)^{1/p}$, $p\ge1$; $\|x\|_\infty=\max_i|x_i|$; $\|A\|_F^2=\sum_{ij}|a_{ij}|^2$.

**Luồng thực thi:** `norms` lấy trị tuyệt đối, tổng lũy thừa, căn hoặc max. Tích vô hướng thực xᵀy dùng trong chiếu.

**Ví dụ tính tay:** x=(3,4): L1=7, L2=5, L∞=4. Hình cầu đơn vị L1 là hình thoi, L2 hình tròn, L∞ hình vuông.

**Kiểm chứng và giới hạn:** So sánh np.linalg.norm; với ma trận, max ở đây là max phần tử, không phải chuẩn toán tử vô cực.



## 3. Đổi cơ sở và ánh xạ tuyến tính

**Mục đích:** Giữ nguyên vector hình học nhưng đổi cách biểu diễn tọa độ.

**Cơ sở toán học:** $B[u]_B=S[u]_S$, $P=B^{-1}S$, $[u]_B=P[u]_S$; với toán tử vuông và cùng quy ước, $A_{new}=P^{-1}A_{old}P$.

**Luồng thực thi:** `change_basis(B,S,u)` tính P bằng inverse rồi nhân u. `kernel` dùng biến tự do trong RREF, `basis` tìm ảnh.

**Ví dụ tính tay:** B=I, S=[[1,1],[0,1]], [u]S=(2,3) thì [u]B=(5,3). Với A=[[1,2],[2,4]], Ker sinh bởi (−2,1), Im sinh bởi (1,2), tổng chiều=2.

**Kiểm chứng và giới hạn:** Kiểm tra BP=S, B(Pu)=Su, AK=0; ánh xạ từ công thức cần dựng ma trận cột từ f(ei), chưa có API tổng quát tự phân tích công thức.



## 4. Gram–Schmidt

**Mục đích:** Tạo hệ trực chuẩn mà không đổi không gian sinh.

**Cơ sở toán học:** $u_j=v_j-\sum_{i<j}(q_i^Tv_j)q_i$, $q_j=u_j/\|u_j\|_2$.

**Luồng thực thi:** `gram_schmidt` trừ hình chiếu lần lượt trên vector đã chuẩn hóa (dạng modified); kiểm tra norm gần 0 trước khi chia.

**Ví dụ tính tay:** v1=(1,1), v2=(1,0): q1=(1,1)/√2; u2=(1/2,−1/2); q2=(1,−1)/√2.

**Kiểm chứng và giới hạn:** QᵀQ≈I và QQᵀB≈B; gần phụ thuộc tuyến tính có thể mất trực giao.



## 5. Trị riêng, chéo hóa và lũy thừa

**Mục đích:** Tìm hướng được biến đổi chỉ bằng hệ số tỷ lệ.

**Cơ sở toán học:** $Av=\lambda v$, $\det(A-\lambda I)=0$; $N_\lambda=\ker(A-\lambda I)$; $A=QDQ^T$ với A đối xứng thực.

**Luồng thực thi:** `characteristic` dùng truy hồi Faddeev–LeVerrier; `eigen_symmetric` xoay Jacobi để triệt phần tử ngoài chéo; `advanced.eigenspaces` dùng nghiệm đa thức np.roots và RREF phức.

**Ví dụ tính tay:** A=[[3,−2],[−2,3]] có λ=1,5, hướng (1,1),(1,−1). A²=Q diag(1,25) Qᵀ.

**Kiểm chứng và giới hạn:** AV≈VΛ, QᵀQ≈I; tổng trị riêng bằng trace, tích bằng det. Nghiệm bội, ma trận không chéo hóa được và đa thức điều kiện xấu cần thận trọng.



## 6. Sylvester, Cholesky và PCA

**Mục đích:** Kiểm tra xác định dương và giảm số chiều.

**Cơ sở toán học:** $x^HAx>0$ với x khác 0; Sylvester: các định thức con chính đầu dương. $A=LL^H$. PCA: $Z=X-\bar X$, $C=Z^TZ/(n-1)$, $T=ZQ_k$.

**Luồng thực thi:** `positive` kiểm tra Hermitian rồi det con; `cholesky` tính từng Lij từ các phần tử trước; `pca` tâm hóa, tìm trị riêng Jacobi và lấy k hướng lớn nhất.

**Ví dụ tính tay:** A=[[4,2],[2,3]] cho L=[[2,0],[1,√2]]. Dữ liệu (1,2),(2,4),(3,6),(4,8) nằm trên một đường nên PCA 1 chiều giữ toàn bộ phương sai.

**Kiểm chứng và giới hạn:** LLᴴ≈A; PCA đối chiếu np.linalg.eigh, dấu vector riêng tùy ý. Cholesky cần xác định dương, không phải mọi ma trận hiệp phương sai đều đủ hạng.



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
