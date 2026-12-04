# Chương 1 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch1.py`](../../mlmath/ch1.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Phép toán và kích thước ma trận

**Mục đích:** Biểu diễn nhiều quan sát và đặc trưng bằng một bảng số.

**Cơ sở toán học:** $A\in\mathbb R^{m\times k}, B\in\mathbb R^{k\times n}$; $C_{ij}=\sum_{l=1}^{k}A_{il}B_{lj}$. Chuyển vị: $(A^T)_{ij}=A_{ji}$. Chuyển vị liên hợp: $(A^H)_{ij}=\overline{A_{ji}}$.

**Luồng thực thi:** `matrix` chuẩn hóa ndarray; `square` kiểm tra vuông; `add` kiểm tra shape; `multiply` duyệt hàng i, cột j và tính tổng theo k, không gọi @ hoặc dot; `transpose` dựng lại từng phần tử; `power` nhân lặp từ I.

**Ví dụ tính tay:** A=[[1,2],[3,4]], B=[[2,0],[1,2]] cho AB=[[4,4],[10,8]]. Ví dụ C21=3·2+4·1=10. A²=[[7,10],[15,22]].

**Kiểm chứng và giới hạn:** So với NumPy; thử shape sai. Nhân tốn O(mkn); power đang nhân lặp |k| lần. k âm cần nghịch đảo; int(k) hiện có thể cắt số lẻ.



## 2. Nhận dạng ma trận

**Mục đích:** Xác định cấu trúc để chọn phép tính thích hợp.

**Cơ sở toán học:** Tam giác trên: aij=0 khi i>j; dưới: aij=0 khi i<j. Đường chéo: cả hai. Đối xứng A=Aᵀ; Hermitian A=Aᴴ. Bậc thang: pivot dịch phải và hàng không ở dưới.

**Luồng thực thi:** `kinds` tìm vị trí khác 0 đầu tiên của từng hàng và so với cấu trúc tam giác, chuyển vị.

**Ví dụ tính tay:** [[2,1],[0,3]] là tam giác trên, bậc thang nhưng không đối xứng. [[2,i],[-i,3]] là Hermitian, không đối xứng theo chuyển vị thường.

**Kiểm chứng và giới hạn:** Tính tay từng tính chất; dung sai số thực có thể làm phân loại phụ thuộc thang đo.



## 3. Định thức Laplace và khử Gauss

**Mục đích:** Kiểm tra khả nghịch, tính hệ số thể tích và so sánh độ phức tạp.

**Cơ sở toán học:** $\det A=\sum_j(-1)^{1+j}a_{1j}\det M_{1j}$. Đổi hàng đổi dấu; cộng bội hàng giữ nguyên định thức; ma trận tam giác có det bằng tích đường chéo.

**Luồng thực thi:** `det_laplace` xóa hàng và cột để gọi đệ quy tới cấp 1; `det_elim` chọn pivot lớn nhất theo trị tuyệt đối, đổi hàng, nhân pivot vào d, khử dưới pivot.

**Ví dụ tính tay:** A=[[1,2],[3,4]]: Laplace 4−6=−2. Khử R2←R2−3R1 cho đường chéo 1,−2, tích −2. Nếu đổi hai hàng trước thì phải đổi dấu.

**Kiểm chứng và giới hạn:** Oracle np.linalg.det; Laplace tăng trưởng giai thừa, khử O(n³). Không lấy thời gian một lần chạy làm kết luận tuyệt đối.



## 4. Hạng và Gauss–Jordan

**Mục đích:** Tìm số hướng độc lập và giải hệ tuyến tính.

**Cơ sở toán học:** rank(A) là số pivot. Với A vuông hạng n, biến đổi [A|I] thành [I|A⁻¹].

**Luồng thực thi:** `rref` duyệt từng cột, chọn pivot, chuẩn hóa hàng, khử cả trên và dưới pivot. `rank` đếm cột pivot; `inverse` kiểm tra n pivot ở khối trái trước khi lấy khối phải.

**Ví dụ tính tay:** A=[[1,2],[3,4]]: R2←R2−3R1; R2←R2/(−2); R1←R1−2R2. Kết quả [I|[[-2,1],[1.5,−0.5]]].

**Kiểm chứng và giới hạn:** Kiểm tra AA⁻¹≈I và np.linalg.inv; [[1,2],[2,4]] phải báo suy biến. Ngưỡng tuyệt đối 1e−10 có thể sai với ma trận rất nhỏ.



## 5. Nghịch đảo bằng phụ hợp và ứng dụng OLS

**Mục đích:** Đối chiếu hai cách tính nghịch đảo; liên hệ hồi quy tuyến tính.

**Cơ sở toán học:** $A^{-1}=\operatorname{adj}(A)/\det A$ khi det khác 0; $X^TXw=X^Ty$.

**Luồng thực thi:** `inverse_adj` tính phần bù đại số đã chuyển vị rồi chia det; OLS ở Ch6 dùng `inverse`.

**Ví dụ tính tay:** A=[[1,2],[3,4]] có adj=[[4,−2],[−3,1]], chia −2 cho cùng nghịch đảo Gauss–Jordan. Với y=1+2x, nghiệm w=[1,2].

**Kiểm chứng và giới hạn:** Dùng lstsq đối chiếu nghiệm; phương trình chuẩn làm bình phương số điều kiện của X, không phù hợp mọi dữ liệu.



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
