# Chương 5 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch5.py`](../../mlmath/ch5.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Mô hình hóa tối ưu và tính lồi

**Mục đích:** Tìm phương án tốt nhất trong miền chấp nhận.

**Cơ sở toán học:** $\min f(x)$ với $g_i(x)\le0$, $h_j(x)=0$. Hàm lồi thỏa Jensen; hàm C² trên miền lồi mở có Hessian bán xác định dương nếu và chỉ nếu lồi.

**Luồng thực thi:** `convex` lấy 30 cặp điểm và Hessian số; `advanced.convex_examples` có 6 hàm kèm nhãn giải tích.

**Ví dụ tính tay:** x²+y² lồi chặt; x² theo (x,y) lồi nhưng không chặt; x²−y² không lồi. x⁴ lồi chặt dù Hessian bằng 0 tại x=0.

**Kiểm chứng và giới hạn:** Dùng Hessian giải tích để chứng minh từng hàm cụ thể. Lấy mẫu chỉ là kiểm tra thực nghiệm, không chứng minh toàn miền.



## 2. Quy hoạch tuyến tính và biến dư

**Mục đích:** Tối ưu hàm tuyến tính dưới ràng buộc tuyến tính.

**Cơ sở toán học:** $\min c^Tx$, $Ax=b$, $x\ge0$. Bất đẳng thức aᵀx≤b đổi thành aᵀx+s=b, s≥0.

**Luồng thực thi:** `lp` gọi scipy.optimize.linprog (đề cho phép), lấy x, fun và phần dư Ax−b.

**Ví dụ tính tay:** Max 3x+2y, x+y≤4, 2x+y≤5: các đỉnh (0,0),(2.5,0),(1,3),(0,4); tối ưu 9 tại (1,3).

**Kiểm chứng và giới hạn:** Tính tay các đỉnh và kiểm tra phần dư; nghiệm solver không thay thế đặc tả mô hình.



## 3. Gradient Descent, Momentum, Newton

**Mục đích:** Giảm loss bằng cập nhật tham số.

**Cơ sở toán học:** $w_{t+1}=w_t-\eta_t g_t$; momentum $v_t=\beta v_{t-1}+g_t$; Newton $d=H^{-1}g$, cập nhật $w-\eta d$.

**Luồng thực thi:** `optimize` lưu path/loss, kiểm tra norm gradient, chọn fixed/decay/backtracking; Armijo giảm eta; nếu truyền H thì dùng inverse Hessian. `ascent` tối thiểu hóa −f.

**Ví dụ tính tay:** f=x²+3y², x0=(2,3), g=(4,18). GD η=0.1 cho (1.6,1.2); Newton η=1 cho (0,0).

**Kiểm chứng và giới hạn:** Kiểm tra loss, gradient norm, nghiệm đóng; chạm steps không có nghĩa hội tụ. Newton tốn giải hệ, H suy biến hoặc không dương gây vấn đề.



## 4. Lagrange và KKT

**Mục đích:** Giải tối ưu có ràng buộc đẳng thức.

**Cơ sở toán học:** $\mathcal L=\tfrac12x^TQx+c^Tx+\lambda^T(Ax-b)$; hệ KKT $\begin{bmatrix}Q&A^T\\A&0\end{bmatrix}[x;\lambda]=[-c;b]$.

**Luồng thực thi:** `lagrange` dựng ma trận khối, gọi inverse Ch1 và lấy n phần tử đầu.

**Ví dụ tính tay:** Min x²+y² với x+y=2: 2x+λ=0, 2y+λ=0 → x=y=1, λ=−2.

**Kiểm chứng và giới hạn:** Đối chiếu nghiệm giải tích/minimize, ràng buộc Ax=b. Hệ KKT cần khả nghịch; điều kiện dừng không đủ cho bài không lồi.



## 5. Vận tải đóng và mở — ví dụ slide

**Mục đích:** Phân phối hàng với chi phí thấp nhất.

**Cơ sở toán học:** $\min\sum_{ij}c_{ij}x_{ij}$, $\sum_jx_{ij}=S_i$, $\sum_ix_{ij}=R_j$, $x_{ij}\ge0$.

**Luồng thực thi:** `transport` cân bằng cung/cầu bằng điểm giả chi phí 0, trải ma trận thành vector, lập A_eq, giải linprog, kiểm tra phần dư và dual gap.

**Ví dụ tính tay:** Cung (1000,800), cầu (800,600), C=[[50,80],[100,40]]. Thêm cầu giả 400; X=[[800,0,200],[0,600,200]], chi phí 64000 nghìn đồng.

**Kiểm chứng và giới hạn:** Thiếu hàng: thêm nguồn giả; dư hàng: thêm đích giả. Hàng giả là thiếu/dư, không phải hàng thực. Đối chiếu nghiệm tay và đối ngẫu; thử cả ba dạng.



## 6. Quy hoạch toàn phương — thuyền và đảo

**Mục đích:** Tìm điểm gần nhất trong đa giác lồi.

**Cơ sở toán học:** $\min\tfrac12\|x-a\|_2^2$ với Gx≤h; $P=I,q=-a,c=a^Ta/2$.

**Luồng thực thi:** `qp` gọi CVXOPT; `nearest_polygon` kiểm tra miền bị chặn, dựng đỉnh, chiếu hình học lên cạnh để làm oracle. SciPy chỉ dự phòng khi thiếu CVXOPT.

**Ví dụ tính tay:** a=(3,2), D=[0,1]²: x*=(1,1), d=√5; giá trị mục tiêu 2.5. Đây là dữ liệu tự chọn minh họa slide, không phải số thầy cho.

**Kiểm chứng và giới hạn:** Kiểm tra Gx≤h, so oracle hình học; nếu a trong miền thì x*=a. Miền rỗng hoặc suy biến không nằm trong hợp đồng demo.



## 7. Logistic Regression L2

**Mục đích:** Ứng dụng tối ưu để tìm trọng số phân loại.

**Cơ sở toán học:** $p=\sigma(Xw)$, $L=\frac1n\sum_i[\log(1+e^{z_i})-y_iz_i]+\frac\lambda2\|w\|^2$, $g=X^T(p-y)/n+\lambda w$.

**Luồng thực thi:** `logistic` trả f,g,H, dùng logaddexp để ổn định; `optimize` huấn luyện bằng gradient hoặc Newton.

**Ví dụ tính tay:** X có cột 1 và x=1,2,3,4; y=0,0,1,1, λ=.1. w=0 cho p=.5; g=[0,−.5].

**Kiểm chứng và giới hạn:** Đối chiếu minimize cùng objective; accuracy chỉ là metric dự đoán, không chứng minh tối ưu. L2 trong code phạt cả hệ số intercept.



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
