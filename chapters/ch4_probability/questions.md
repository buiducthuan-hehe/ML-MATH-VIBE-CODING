# Câu hỏi phản biện — Chương 4

## 1. P(A|B) khác P(B|A)?
Khác biến cố điều kiện và mẫu số; liên hệ qua Bayes.

## 2. Cov=0 có độc lập không?
Không; X đối xứng quanh 0 và Y=X² là phản ví dụ.

## 3. PDF có phải xác suất tại điểm?
Không, phải tích phân trên khoảng.

## 4. Monte Carlo sai số ra sao?
Sai số chuẩn thường giảm theo 1/√N với mẫu độc lập.

## 5. Laplace smoothing làm gì?
Tránh xác suất 0 khi đặc trưng chưa xuất hiện trong lớp.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Đếm và xác suất có điều kiện: mục đích và cách chạy là gì?

Đếm số trường hợp và cập nhật xác suất khi có thông tin. `perm` nhân số nguyên liên tiếp, `comb` chia nguyên; `bayes` nhân prior và likelihood rồi chuẩn hóa.

**Công thức cần nhớ:** P(n,k)=n!/(n−k)!; C(n,k)=P(n,k)/k!; P(A|E)=P(A∩E)/P(E).

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Chọn 2 trong 5 có 10 cách; sắp thứ tự 2 trong 5 có 20 cách. Với prior 0.4,0.6 và likelihood 0.1,0.2, posterior 0.25,0.75.

So math.comb, tính tay và Monte Carlo; P(E)=0 phải lỗi, đầu vào xác suất hợp lệ cần người gọi bảo đảm.

### M2.1. Phân phối và sinh mẫu: mục đích và cách chạy là gì?

Mô hình hóa đại lượng rời rạc/liên tục. `pdf` thực hiện công thức của normal, uniform, exponential, binomial, poisson, hypergeometric; `cdf` tổng PMF hoặc công thức giải tích. `sample` dùng biến đổi ngược đều/mũ và RNG NumPy cho một số phân phối.

**Công thức cần nhớ:** PMF là xác suất tại điểm rời rạc; PDF là mật độ, xác suất liên tục là tích phân; $F(x)=P(X\le x)$.

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: B(3,0.5) có P(X=2)=3/8. U(0,2) có mật độ 0.5; P(X≤1)=0.5. Mũ λ=2 có F(1)=1−e⁻².

So scipy.stats; kiểm tra tổng PMF≈1. Chưa kiểm tra đầy đủ tham số; không dùng sample cho siêu bội vì nhánh mặc định Poisson; V4 có thí nghiệm siêu bội riêng.

### M3.1. Kỳ vọng, phương sai, mốt, trung vị: mục đích và cách chạy là gì?

Tóm tắt vị trí và rủi ro của phân phối. `discrete` sắp x tăng dần, tính trọng số, chọn mode và phần tử đầu tiên có CDF≥0.5.

**Công thức cần nhớ:** $\mu=\sum x_ip_i$, $\operatorname{Var}(X)=\sum (x_i-\mu)^2p_i$.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Phương án A luôn bằng 2 có Var=0; B nhận 0 hoặc 4 với p=0.5 có E=2, Var=4.

Tính tay; mốt có thể không duy nhất, code trả một giá trị.

### M4.1. Markov, Chebyshev, LLN và CLT: mục đích và cách chạy là gì?

Đánh giá cận xác suất và độ ổn định của trung bình mẫu. `experiments.evidence` mô phỏng cận và CLT, V4 thêm minh chứng trung bình tích lũy.

**Công thức cần nhớ:** $P(X\ge a)\le E(X)/a$ với X không âm; $P(|X-\mu|\ge k)\le\sigma^2/k^2$. LLN: trung bình hội tụ; CLT: $\bar X\approx N(\mu,\sigma^2/n)$ trong điều kiện thích hợp.

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: X có E=2, Var=1: P(X≥6)≤1/3; P(|X−2|≥2)≤1/4. Cận không nhất thiết sát xác suất thật.

Đối chiếu tần suất mô phỏng với cận; tăng n làm giảm độ phân tán trung bình, không bảo đảm sai số giảm đơn điệu từng lần chạy.

### M5.1. Vector ngẫu nhiên và chuẩn nhiều chiều: mục đích và cách chạy là gì?

Mô tả sự phụ thuộc giữa các đặc trưng. `joint` tính biên, moment, E(Y|X) và tỷ trọng s tối thiểu phương sai trong [0,1]. `mvnormal` dùng ZLᵀ+μ, LLᵀ=C từ Ch2.

**Công thức cần nhớ:** $p_X(i)=\sum_j p_{ij}$, $\operatorname{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$, $\rho=\operatorname{Cov}/(\sigma_X\sigma_Y)$.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: X=−1,0,1 đồng xác suất, Y=X²: cov=0 nhưng Y phụ thuộc X. Với C=[[1,.5],[.5,1]], hai đặc trưng tương quan dương.

Tổng bảng phải 1; phương sai bằng 0 thì tương quan không xác định; covariance mẫu chỉ xấp xỉ lý thuyết.

### M6.1. Categorical Naive Bayes: mục đích và cách chạy là gì?

Phân loại mẫu mới từ xác suất có điều kiện. `naive_bayes` đếm theo lớp và giá trị, cộng log likelihood, chuẩn hóa score và chọn argmax.

**Công thức cần nhớ:** $P(c|z)\propto P(c)\prod_j P(z_j|c)$; smoothing $(N_{cjv}+\alpha)/(N_c+\alpha K_j)$.

### M6.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Hai lớp mỗi lớp 2 mẫu; lớp 0 có hai giá trị 0, lớp 1 có hai giá trị 1. Với z=1, α=1, likelihood 1/4 và 3/4; dự đoán lớp 1.

Đối chiếu tính tay; giả định độc lập có điều kiện, không suy ra từ độc lập biên. Cần thống nhất tập category cho giá trị chưa gặp.
