# Câu hỏi phản biện — Chương 5

## 1. Lồi và lồi chặt khác nhau?
Lồi chặt có bất đẳng thức nghiêm giữa hai điểm khác nhau; nếu cực tiểu tồn tại thì duy nhất.

## 2. Vận tải mở xử lý thế nào?
Thêm điểm phát/thu giả có lượng chênh lệch và chi phí 0 theo đề.

## 3. Newton nhanh nhưng đắt ở đâu?
Tính Hessian và giải hệ tuyến tính mỗi bước.

## 4. Tại sao GD không hội tụ?
Learning rate quá lớn, hàm không phù hợp hoặc số bước thiếu.

## 5. Vì sao QP chiếu điểm?
Bình phương khoảng cách là hàm toàn phương lồi, miền Gx≤h lồi.

## 6. Điểm thu giả nghĩa là gì?
Lượng cung không vận chuyển tới điểm nhận thật, không phải kho thực.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Mô hình hóa tối ưu và tính lồi: mục đích và cách chạy là gì?

Tìm phương án tốt nhất trong miền chấp nhận. `convex` lấy 30 cặp điểm và Hessian số; `advanced.convex_examples` có 6 hàm kèm nhãn giải tích.

**Công thức cần nhớ:** $\min f(x)$ với $g_i(x)\le0$, $h_j(x)=0$. Hàm lồi thỏa Jensen; hàm C² trên miền lồi mở có Hessian bán xác định dương nếu và chỉ nếu lồi.

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: x²+y² lồi chặt; x² theo (x,y) lồi nhưng không chặt; x²−y² không lồi. x⁴ lồi chặt dù Hessian bằng 0 tại x=0.

Dùng Hessian giải tích để chứng minh từng hàm cụ thể. Lấy mẫu chỉ là kiểm tra thực nghiệm, không chứng minh toàn miền.

### M2.1. Quy hoạch tuyến tính và biến dư: mục đích và cách chạy là gì?

Tối ưu hàm tuyến tính dưới ràng buộc tuyến tính. `lp` gọi scipy.optimize.linprog (đề cho phép), lấy x, fun và phần dư Ax−b.

**Công thức cần nhớ:** $\min c^Tx$, $Ax=b$, $x\ge0$. Bất đẳng thức aᵀx≤b đổi thành aᵀx+s=b, s≥0.

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Max 3x+2y, x+y≤4, 2x+y≤5: các đỉnh (0,0),(2.5,0),(1,3),(0,4); tối ưu 9 tại (1,3).

Tính tay các đỉnh và kiểm tra phần dư; nghiệm solver không thay thế đặc tả mô hình.

### M3.1. Gradient Descent, Momentum, Newton: mục đích và cách chạy là gì?

Giảm loss bằng cập nhật tham số. `optimize` lưu path/loss, kiểm tra norm gradient, chọn fixed/decay/backtracking; Armijo giảm eta; nếu truyền H thì dùng inverse Hessian. `ascent` tối thiểu hóa −f.

**Công thức cần nhớ:** $w_{t+1}=w_t-\eta_t g_t$; momentum $v_t=\beta v_{t-1}+g_t$; Newton $d=H^{-1}g$, cập nhật $w-\eta d$.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: f=x²+3y², x0=(2,3), g=(4,18). GD η=0.1 cho (1.6,1.2); Newton η=1 cho (0,0).

Kiểm tra loss, gradient norm, nghiệm đóng; chạm steps không có nghĩa hội tụ. Newton tốn giải hệ, H suy biến hoặc không dương gây vấn đề.

### M4.1. Lagrange và KKT: mục đích và cách chạy là gì?

Giải tối ưu có ràng buộc đẳng thức. `lagrange` dựng ma trận khối, gọi inverse Ch1 và lấy n phần tử đầu.

**Công thức cần nhớ:** $\mathcal L=\tfrac12x^TQx+c^Tx+\lambda^T(Ax-b)$; hệ KKT $\begin{bmatrix}Q&A^T\\A&0\end{bmatrix}[x;\lambda]=[-c;b]$.

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Min x²+y² với x+y=2: 2x+λ=0, 2y+λ=0 → x=y=1, λ=−2.

Đối chiếu nghiệm giải tích/minimize, ràng buộc Ax=b. Hệ KKT cần khả nghịch; điều kiện dừng không đủ cho bài không lồi.

### M5.1. Vận tải đóng và mở — ví dụ slide: mục đích và cách chạy là gì?

Phân phối hàng với chi phí thấp nhất. `transport` cân bằng cung/cầu bằng điểm giả chi phí 0, trải ma trận thành vector, lập A_eq, giải linprog, kiểm tra phần dư và dual gap.

**Công thức cần nhớ:** $\min\sum_{ij}c_{ij}x_{ij}$, $\sum_jx_{ij}=S_i$, $\sum_ix_{ij}=R_j$, $x_{ij}\ge0$.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Cung (1000,800), cầu (800,600), C=[[50,80],[100,40]]. Thêm cầu giả 400; X=[[800,0,200],[0,600,200]], chi phí 64000 nghìn đồng.

Thiếu hàng: thêm nguồn giả; dư hàng: thêm đích giả. Hàng giả là thiếu/dư, không phải hàng thực. Đối chiếu nghiệm tay và đối ngẫu; thử cả ba dạng.

### M6.1. Quy hoạch toàn phương — thuyền và đảo: mục đích và cách chạy là gì?

Tìm điểm gần nhất trong đa giác lồi. `qp` gọi CVXOPT; `nearest_polygon` kiểm tra miền bị chặn, dựng đỉnh, chiếu hình học lên cạnh để làm oracle. SciPy chỉ dự phòng khi thiếu CVXOPT.

**Công thức cần nhớ:** $\min\tfrac12\|x-a\|_2^2$ với Gx≤h; $P=I,q=-a,c=a^Ta/2$.

### M6.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: a=(3,2), D=[0,1]²: x*=(1,1), d=√5; giá trị mục tiêu 2.5. Đây là dữ liệu tự chọn minh họa slide, không phải số thầy cho.

Kiểm tra Gx≤h, so oracle hình học; nếu a trong miền thì x*=a. Miền rỗng hoặc suy biến không nằm trong hợp đồng demo.

### M7.1. Logistic Regression L2: mục đích và cách chạy là gì?

Ứng dụng tối ưu để tìm trọng số phân loại. `logistic` trả f,g,H, dùng logaddexp để ổn định; `optimize` huấn luyện bằng gradient hoặc Newton.

**Công thức cần nhớ:** $p=\sigma(Xw)$, $L=\frac1n\sum_i[\log(1+e^{z_i})-y_iz_i]+\frac\lambda2\|w\|^2$, $g=X^T(p-y)/n+\lambda w$.

### M7.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: X có cột 1 và x=1,2,3,4; y=0,0,1,1, λ=.1. w=0 cho p=.5; g=[0,−.5].

Đối chiếu minimize cùng objective; accuracy chỉ là metric dự đoán, không chứng minh tối ưu. L2 trong code phạt cả hệ số intercept.
