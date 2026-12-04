# Chương 4 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch4.py`](../../mlmath/ch4.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Đếm và xác suất có điều kiện

**Mục đích:** Đếm số trường hợp và cập nhật xác suất khi có thông tin.

**Cơ sở toán học:** P(n,k)=n!/(n−k)!; C(n,k)=P(n,k)/k!; P(A|E)=P(A∩E)/P(E).

**Luồng thực thi:** `perm` nhân số nguyên liên tiếp, `comb` chia nguyên; `bayes` nhân prior và likelihood rồi chuẩn hóa.

**Ví dụ tính tay:** Chọn 2 trong 5 có 10 cách; sắp thứ tự 2 trong 5 có 20 cách. Với prior 0.4,0.6 và likelihood 0.1,0.2, posterior 0.25,0.75.

**Kiểm chứng và giới hạn:** So math.comb, tính tay và Monte Carlo; P(E)=0 phải lỗi, đầu vào xác suất hợp lệ cần người gọi bảo đảm.



## 2. Phân phối và sinh mẫu

**Mục đích:** Mô hình hóa đại lượng rời rạc/liên tục.

**Cơ sở toán học:** PMF là xác suất tại điểm rời rạc; PDF là mật độ, xác suất liên tục là tích phân; $F(x)=P(X\le x)$.

**Luồng thực thi:** `pdf` thực hiện công thức của normal, uniform, exponential, binomial, poisson, hypergeometric; `cdf` tổng PMF hoặc công thức giải tích. `sample` dùng biến đổi ngược đều/mũ và RNG NumPy cho một số phân phối.

**Ví dụ tính tay:** B(3,0.5) có P(X=2)=3/8. U(0,2) có mật độ 0.5; P(X≤1)=0.5. Mũ λ=2 có F(1)=1−e⁻².

**Kiểm chứng và giới hạn:** So scipy.stats; kiểm tra tổng PMF≈1. Chưa kiểm tra đầy đủ tham số; không dùng sample cho siêu bội vì nhánh mặc định Poisson; V4 có thí nghiệm siêu bội riêng.



## 3. Kỳ vọng, phương sai, mốt, trung vị

**Mục đích:** Tóm tắt vị trí và rủi ro của phân phối.

**Cơ sở toán học:** $\mu=\sum x_ip_i$, $\operatorname{Var}(X)=\sum (x_i-\mu)^2p_i$.

**Luồng thực thi:** `discrete` sắp x tăng dần, tính trọng số, chọn mode và phần tử đầu tiên có CDF≥0.5.

**Ví dụ tính tay:** Phương án A luôn bằng 2 có Var=0; B nhận 0 hoặc 4 với p=0.5 có E=2, Var=4.

**Kiểm chứng và giới hạn:** Tính tay; mốt có thể không duy nhất, code trả một giá trị.



## 4. Markov, Chebyshev, LLN và CLT

**Mục đích:** Đánh giá cận xác suất và độ ổn định của trung bình mẫu.

**Cơ sở toán học:** $P(X\ge a)\le E(X)/a$ với X không âm; $P(|X-\mu|\ge k)\le\sigma^2/k^2$. LLN: trung bình hội tụ; CLT: $\bar X\approx N(\mu,\sigma^2/n)$ trong điều kiện thích hợp.

**Luồng thực thi:** `experiments.evidence` mô phỏng cận và CLT, V4 thêm minh chứng trung bình tích lũy.

**Ví dụ tính tay:** X có E=2, Var=1: P(X≥6)≤1/3; P(|X−2|≥2)≤1/4. Cận không nhất thiết sát xác suất thật.

**Kiểm chứng và giới hạn:** Đối chiếu tần suất mô phỏng với cận; tăng n làm giảm độ phân tán trung bình, không bảo đảm sai số giảm đơn điệu từng lần chạy.



## 5. Vector ngẫu nhiên và chuẩn nhiều chiều

**Mục đích:** Mô tả sự phụ thuộc giữa các đặc trưng.

**Cơ sở toán học:** $p_X(i)=\sum_j p_{ij}$, $\operatorname{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$, $\rho=\operatorname{Cov}/(\sigma_X\sigma_Y)$.

**Luồng thực thi:** `joint` tính biên, moment, E(Y|X) và tỷ trọng s tối thiểu phương sai trong [0,1]. `mvnormal` dùng ZLᵀ+μ, LLᵀ=C từ Ch2.

**Ví dụ tính tay:** X=−1,0,1 đồng xác suất, Y=X²: cov=0 nhưng Y phụ thuộc X. Với C=[[1,.5],[.5,1]], hai đặc trưng tương quan dương.

**Kiểm chứng và giới hạn:** Tổng bảng phải 1; phương sai bằng 0 thì tương quan không xác định; covariance mẫu chỉ xấp xỉ lý thuyết.



## 6. Categorical Naive Bayes

**Mục đích:** Phân loại mẫu mới từ xác suất có điều kiện.

**Cơ sở toán học:** $P(c|z)\propto P(c)\prod_j P(z_j|c)$; smoothing $(N_{cjv}+\alpha)/(N_c+\alpha K_j)$.

**Luồng thực thi:** `naive_bayes` đếm theo lớp và giá trị, cộng log likelihood, chuẩn hóa score và chọn argmax.

**Ví dụ tính tay:** Hai lớp mỗi lớp 2 mẫu; lớp 0 có hai giá trị 0, lớp 1 có hai giá trị 1. Với z=1, α=1, likelihood 1/4 và 3/4; dự đoán lớp 1.

**Kiểm chứng và giới hạn:** Đối chiếu tính tay; giả định độc lập có điều kiện, không suy ra từ độc lập biên. Cần thống nhất tập category cho giá trị chưa gặp.



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
