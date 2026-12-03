# Câu hỏi phản biện — Chương 2

## 1. Gram–Schmidt có thể sai khi nào?
Các vector gần phụ thuộc; sai số làm tròn mất trực giao. Đo QᵀQ−I.

## 2. Đổi cơ sở hướng nào?
P=B⁻¹S chuyển tọa độ từ S sang B; kiểm BP=S.

## 3. Ảnh và nhân là gì?
Ảnh là tập Ax; nhân là tập x sao cho Ax=0.

## 4. Vì sao đối xứng chéo hóa được?
Định lý phổ cho cơ sở riêng trực chuẩn.

## 5. PCA giữ gì?
Các hướng phương sai lớn nhất, không nhất thiết giữ mọi thông tin phân lớp.

## 6. Cholesky dùng ở đâu?
Sinh chuẩn nhiều chiều và xử lý hệ xác định dương.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Hệ sinh, cơ sở, số chiều: mục đích và cách chạy là gì?

Tách các hướng độc lập khỏi hệ vector. `basis` dùng cột pivot từ RREF nhưng lấy cột của ma trận ban đầu; không lấy cột RREF làm cơ sở ảnh.

**Công thức cần nhớ:** Hệ cột độc lập khi rank bằng số cột; cơ sở là hệ độc lập sinh cùng không gian. dim Im(A)=rank(A).

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: v1=(1,0), v2=(0,1), v3=(1,1) có v3=v1+v2; cơ sở v1,v2 và số chiều 2.

Đối chiếu rank, khả năng biểu diễn mọi cột; dung sai pivot ảnh hưởng kết luận.

### M2.1. Chuẩn và tích vô hướng: mục đích và cách chạy là gì?

Đo độ dài, khoảng cách, độ lớn sai số. `norms` lấy trị tuyệt đối, tổng lũy thừa, căn hoặc max. Tích vô hướng thực xᵀy dùng trong chiếu.

**Công thức cần nhớ:** $\|x\|_p=(\sum_i|x_i|^p)^{1/p}$, $p\ge1$; $\|x\|_\infty=\max_i|x_i|$; $\|A\|_F^2=\sum_{ij}|a_{ij}|^2$.

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: x=(3,4): L1=7, L2=5, L∞=4. Hình cầu đơn vị L1 là hình thoi, L2 hình tròn, L∞ hình vuông.

So sánh np.linalg.norm; với ma trận, max ở đây là max phần tử, không phải chuẩn toán tử vô cực.

### M3.1. Đổi cơ sở và ánh xạ tuyến tính: mục đích và cách chạy là gì?

Giữ nguyên vector hình học nhưng đổi cách biểu diễn tọa độ. `change_basis(B,S,u)` tính P bằng inverse rồi nhân u. `kernel` dùng biến tự do trong RREF, `basis` tìm ảnh.

**Công thức cần nhớ:** $B[u]_B=S[u]_S$, $P=B^{-1}S$, $[u]_B=P[u]_S$; với toán tử vuông và cùng quy ước, $A_{new}=P^{-1}A_{old}P$.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: B=I, S=[[1,1],[0,1]], [u]S=(2,3) thì [u]B=(5,3). Với A=[[1,2],[2,4]], Ker sinh bởi (−2,1), Im sinh bởi (1,2), tổng chiều=2.

Kiểm tra BP=S, B(Pu)=Su, AK=0; ánh xạ từ công thức cần dựng ma trận cột từ f(ei), chưa có API tổng quát tự phân tích công thức.

### M4.1. Gram–Schmidt: mục đích và cách chạy là gì?

Tạo hệ trực chuẩn mà không đổi không gian sinh. `gram_schmidt` trừ hình chiếu lần lượt trên vector đã chuẩn hóa (dạng modified); kiểm tra norm gần 0 trước khi chia.

**Công thức cần nhớ:** $u_j=v_j-\sum_{i<j}(q_i^Tv_j)q_i$, $q_j=u_j/\|u_j\|_2$.

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: v1=(1,1), v2=(1,0): q1=(1,1)/√2; u2=(1/2,−1/2); q2=(1,−1)/√2.

QᵀQ≈I và QQᵀB≈B; gần phụ thuộc tuyến tính có thể mất trực giao.

### M5.1. Trị riêng, chéo hóa và lũy thừa: mục đích và cách chạy là gì?

Tìm hướng được biến đổi chỉ bằng hệ số tỷ lệ. `characteristic` dùng truy hồi Faddeev–LeVerrier; `eigen_symmetric` xoay Jacobi để triệt phần tử ngoài chéo; `advanced.eigenspaces` dùng nghiệm đa thức np.roots và RREF phức.

**Công thức cần nhớ:** $Av=\lambda v$, $\det(A-\lambda I)=0$; $N_\lambda=\ker(A-\lambda I)$; $A=QDQ^T$ với A đối xứng thực.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[3,−2],[−2,3]] có λ=1,5, hướng (1,1),(1,−1). A²=Q diag(1,25) Qᵀ.

AV≈VΛ, QᵀQ≈I; tổng trị riêng bằng trace, tích bằng det. Nghiệm bội, ma trận không chéo hóa được và đa thức điều kiện xấu cần thận trọng.

### M6.1. Sylvester, Cholesky và PCA: mục đích và cách chạy là gì?

Kiểm tra xác định dương và giảm số chiều. `positive` kiểm tra Hermitian rồi det con; `cholesky` tính từng Lij từ các phần tử trước; `pca` tâm hóa, tìm trị riêng Jacobi và lấy k hướng lớn nhất.

**Công thức cần nhớ:** $x^HAx>0$ với x khác 0; Sylvester: các định thức con chính đầu dương. $A=LL^H$. PCA: $Z=X-\bar X$, $C=Z^TZ/(n-1)$, $T=ZQ_k$.

### M6.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[4,2],[2,3]] cho L=[[2,0],[1,√2]]. Dữ liệu (1,2),(2,4),(3,6),(4,8) nằm trên một đường nên PCA 1 chiều giữ toàn bộ phương sai.

LLᴴ≈A; PCA đối chiếu np.linalg.eigh, dấu vector riêng tùy ý. Cholesky cần xác định dương, không phải mọi ma trận hiệp phương sai đều đủ hạng.
