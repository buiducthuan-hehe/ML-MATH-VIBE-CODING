# Câu hỏi phản biện — Chương 1

## 1. Vì sao Laplace chậm?
Mỗi cấp khai triển tạo nhiều định thức con; khử hàng chỉ khoảng O(n³).

## 2. Pivot lớn có tác dụng gì?
Giảm nguy cơ chia cho số rất nhỏ; không bảo đảm sai số nhỏ với mọi ma trận.

## 3. Rank và det liên hệ?
Ma trận vuông khả nghịch khi rank=n, tương đương det khác 0 trong toán chính xác.

## 4. Oracle độc lập là gì?
Đáp án tính tay hoặc NumPy, không dùng chính hàm đang test để sinh đáp án.

## 5. Vì sao gần suy biến nguy hiểm?
Số điều kiện lớn, nhiễu nhỏ đầu vào có thể khuếch đại trong nghiệm.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Phép toán và kích thước ma trận: mục đích và cách chạy là gì?

Biểu diễn nhiều quan sát và đặc trưng bằng một bảng số. `matrix` chuẩn hóa ndarray; `square` kiểm tra vuông; `add` kiểm tra shape; `multiply` duyệt hàng i, cột j và tính tổng theo k, không gọi @ hoặc dot; `transpose` dựng lại từng phần tử; `power` nhân lặp từ I.

**Công thức cần nhớ:** $A\in\mathbb R^{m\times k}, B\in\mathbb R^{k\times n}$; $C_{ij}=\sum_{l=1}^{k}A_{il}B_{lj}$. Chuyển vị: $(A^T)_{ij}=A_{ji}$. Chuyển vị liên hợp: $(A^H)_{ij}=\overline{A_{ji}}$.

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[1,2],[3,4]], B=[[2,0],[1,2]] cho AB=[[4,4],[10,8]]. Ví dụ C21=3·2+4·1=10. A²=[[7,10],[15,22]].

So với NumPy; thử shape sai. Nhân tốn O(mkn); power đang nhân lặp |k| lần. k âm cần nghịch đảo; int(k) hiện có thể cắt số lẻ.

### M2.1. Nhận dạng ma trận: mục đích và cách chạy là gì?

Xác định cấu trúc để chọn phép tính thích hợp. `kinds` tìm vị trí khác 0 đầu tiên của từng hàng và so với cấu trúc tam giác, chuyển vị.

**Công thức cần nhớ:** Tam giác trên: aij=0 khi i>j; dưới: aij=0 khi i<j. Đường chéo: cả hai. Đối xứng A=Aᵀ; Hermitian A=Aᴴ. Bậc thang: pivot dịch phải và hàng không ở dưới.

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: [[2,1],[0,3]] là tam giác trên, bậc thang nhưng không đối xứng. [[2,i],[-i,3]] là Hermitian, không đối xứng theo chuyển vị thường.

Tính tay từng tính chất; dung sai số thực có thể làm phân loại phụ thuộc thang đo.

### M3.1. Định thức Laplace và khử Gauss: mục đích và cách chạy là gì?

Kiểm tra khả nghịch, tính hệ số thể tích và so sánh độ phức tạp. `det_laplace` xóa hàng và cột để gọi đệ quy tới cấp 1; `det_elim` chọn pivot lớn nhất theo trị tuyệt đối, đổi hàng, nhân pivot vào d, khử dưới pivot.

**Công thức cần nhớ:** $\det A=\sum_j(-1)^{1+j}a_{1j}\det M_{1j}$. Đổi hàng đổi dấu; cộng bội hàng giữ nguyên định thức; ma trận tam giác có det bằng tích đường chéo.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[1,2],[3,4]]: Laplace 4−6=−2. Khử R2←R2−3R1 cho đường chéo 1,−2, tích −2. Nếu đổi hai hàng trước thì phải đổi dấu.

Oracle np.linalg.det; Laplace tăng trưởng giai thừa, khử O(n³). Không lấy thời gian một lần chạy làm kết luận tuyệt đối.

### M4.1. Hạng và Gauss–Jordan: mục đích và cách chạy là gì?

Tìm số hướng độc lập và giải hệ tuyến tính. `rref` duyệt từng cột, chọn pivot, chuẩn hóa hàng, khử cả trên và dưới pivot. `rank` đếm cột pivot; `inverse` kiểm tra n pivot ở khối trái trước khi lấy khối phải.

**Công thức cần nhớ:** rank(A) là số pivot. Với A vuông hạng n, biến đổi [A|I] thành [I|A⁻¹].

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[1,2],[3,4]]: R2←R2−3R1; R2←R2/(−2); R1←R1−2R2. Kết quả [I|[[-2,1],[1.5,−0.5]]].

Kiểm tra AA⁻¹≈I và np.linalg.inv; [[1,2],[2,4]] phải báo suy biến. Ngưỡng tuyệt đối 1e−10 có thể sai với ma trận rất nhỏ.

### M5.1. Nghịch đảo bằng phụ hợp và ứng dụng OLS: mục đích và cách chạy là gì?

Đối chiếu hai cách tính nghịch đảo; liên hệ hồi quy tuyến tính. `inverse_adj` tính phần bù đại số đã chuyển vị rồi chia det; OLS ở Ch6 dùng `inverse`.

**Công thức cần nhớ:** $A^{-1}=\operatorname{adj}(A)/\det A$ khi det khác 0; $X^TXw=X^Ty$.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: A=[[1,2],[3,4]] có adj=[[4,−2],[−3,1]], chia −2 cho cùng nghịch đảo Gauss–Jordan. Với y=1+2x, nghiệm w=[1,2].

Dùng lstsq đối chiếu nghiệm; phương trình chuẩn làm bình phương số điều kiện của X, không phù hợp mọi dữ liệu.
