# Chương 6 — Cơ sở toán học và thuật toán


Tài liệu diễn giải sau khi rà soát mã V4. Công thức và ví dụ tính tay là cơ sở độc lập; kết quả thực nghiệm xem `analysis.md`.


**Mã thực thi:** [`mlmath/ch6.py`](../../mlmath/ch6.py) và các hàm bổ sung trong [`advanced.py`](../../mlmath/advanced.py).


## 1. Đặc trưng mẫu và dữ liệu nhóm

**Mục đích:** Ước lượng vị trí và độ phân tán từ quan sát.

**Cơ sở toán học:** $\bar x=\sum x_i/n$, $S^2=\sum(x_i-\bar x)^2/n$, $s^2=\sum(x_i-\bar x)^2/(n-1)$.

**Luồng thực thi:** `stats` dùng counts làm trọng số nếu có; `covariance` tâm hóa X và chia n−ddof.

**Ví dụ tính tay:** [2,3,4,5,6,7,8] có mean=5, tổng lệch bình phương 28, S²=4, s²=28/6. Dữ liệu nhóm dùng trung điểm khoảng nên chỉ xấp xỉ.

**Kiểm chứng và giới hạn:** np.var(ddof=0/1), np.cov; n=1 không có phương sai hiệu chỉnh. Giả định mẫu iid có phương sai hữu hạn để nói không chệch.



## 2. Khoảng tin cậy trung bình, tỷ lệ, phương sai

**Mục đích:** Định lượng bất định khi ước lượng tham số.

**Cơ sở toán học:** Mean biết σ: $\bar x\pm z_{1-\alpha/2}\sigma/\sqrt n$; chưa biết σ dùng t. Tỷ lệ Wald: $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$. Variance: $[(n-1)s^2/\chi^2_{1-\alpha/2},(n-1)s^2/\chi^2_{\alpha/2}]$.

**Luồng thực thi:** `ci` chọn phân vị theo kind, sigma và side. Một phía dùng α thay α/2 và cận vô hạn hoặc 0 theo miền.

**Ví dụ tính tay:** Với mẫu [2,...,8], mean 5, s=√(28/6), df=6; CI t 95% khoảng [3.002,6.998].

**Kiểm chứng và giới hạn:** Mean t và variance cần giả định chuẩn để chính xác ở mẫu nhỏ; Wald xấp xỉ và có thể ra ngoài [0,1].



## 3. Độ phủ và tính chệch

**Mục đích:** Kiểm tra tính chất thống kê bằng thí nghiệm lặp.

**Cơ sở toán học:** $E(S^2)=(n-1)\sigma^2/n$; $E(s^2)=\sigma^2$. Coverage = số khoảng chứa tham số thật / số lần lặp.

**Luồng thực thi:** `coverage` sinh mẫu chuẩn lặp; `advanced.coverage_sides` vector hóa 10000 lần cho 4 loại CI và 3 phía.

**Ví dụ tính tay:** Mức 95% với 10000 lần có độ lệch chuẩn tần suất khoảng √(.95·.05/10000)=0.00218.

**Kiểm chứng và giới hạn:** So mức danh nghĩa và coverage thực; không ép kết quả đúng 95%. Vector hóa coverage không tự chứng minh hàm ci đúng mọi nhánh.



## 4. OLS

**Mục đích:** Tìm đường hồi quy tối thiểu tổng sai số bình phương.

**Cơ sở toán học:** $\hat w=(X^TX)^{-1}X^Ty$ khi X đủ hạng cột; đạo hàm SSE bằng 0.

**Luồng thực thi:** `ols` dùng inverse Ch1; đa thức và nhiều biến biểu diễn bằng thêm cột đặc trưng. Ch3 có gradient và Hessian để kiểm chứng.

**Ví dụ tính tay:** x=1,2,3,4, y=3,5,7,9: w=(1,2), dự đoán khớp cả 4 quan sát.

**Kiểm chứng và giới hạn:** np.linalg.lstsq/polyfit; phương trình chuẩn không dùng khi thiếu hạng nếu không xử lý thêm. SSE=0 trên mẫu không nói lên khả năng tổng quát.



## 5. MLE

**Mục đích:** Chọn tham số làm dữ liệu quan sát có likelihood lớn nhất.

**Cơ sở toán học:** Normal: $\hat\mu=\bar x,\hat\sigma^2=S^2$; đa chiều: mean và covariance mẫu số n; categorical: $\hat p_j=N_j/n$; mũ: $\hat\lambda=1/\bar x$.

**Luồng thực thi:** `mle` trả tham số theo kind; Poisson dùng mean ở nhánh cuối. V3 đối chiếu normal bằng tối ưu số; V4 kiểm tra đa chiều và categorical.

**Ví dụ tính tay:** [2,...,8] cho μ=5, variance=4. Categorical [0,0,1,2] cho [0.5,0.25,0.25].

**Kiểm chứng và giới hạn:** norm.fit trả sigma chứ không phải variance. Tối ưu đa chiều/categorical bằng số còn thiếu; hàm không validate đầy đủ tên phân phối.



## 6. MAP Beta–Bernoulli và Gaussian classifier

**Mục đích:** Kết hợp tiên nghiệm, sau đó dùng ước lượng để phân lớp.

**Cơ sở toán học:** $p(\theta|D)\propto p(D|\theta)p(\theta)$; posterior Beta(m+α,n−m+β); mode nội miền $(m+α−1)/(n+α+β−2)$.

**Luồng thực thi:** `map_beta` xử lý nghiệm nội miền hoặc một số mode biên, báo lỗi khi không duy nhất/khó xác định. `gaussian_classifier` ước lượng mean,cov từng lớp, thêm 1e−6I, tính log Bayes.

**Ví dụ tính tay:** m=7,n=10, Beta(2,2): MLE=.7, MAP=8/12≈.6667. Với n=1000,m=700: MAP=701/1002≈.6996.

**Kiểm chứng và giới hạn:** MAP tiến gần MLE khi n tăng với prior cố định; không dùng công thức mode nội miền nếu tham số posterior≤1. Gaussian cần covariance khả nghịch; ridge chỉ là ổn định số học.



## Đọc tiếp

- [Đặc tả đầu vào/đầu ra](spec.md) — hợp đồng và Oracle.

- [Bài tập có lời giải](exercises.md) — dữ liệu và cách đối chiếu.

- [Phân tích thực nghiệm](analysis.md) — biểu đồ và kết luận.

- [Vấn đáp](questions.md).
