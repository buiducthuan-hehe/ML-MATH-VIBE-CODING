# Câu hỏi phản biện — Chương 6

## 1. Vì sao MLE phương sai chệch?
Ước lượng mean từ cùng mẫu làm mất một bậc tự do; kỳ vọng bằng (n−1)σ²/n.

## 2. CI 95% nghĩa gì?
Nếu lặp quy trình, khoảng 95% khoảng tạo ra chứa tham số thật dưới giả định.

## 3. MAP khác MLE?
MAP thêm prior; prior đều cho cùng tập nghiệm trong trường hợp phù hợp.

## 4. MLE categorical ra gì?
Tỷ lệ đếm mỗi lớp theo thứ tự lớp.

## 5. OLS và MLE liên hệ?
Với nhiễu Gaussian độc lập cùng phương sai, tối đa likelihood theo w tương đương min SSE.

## 6. Wald có giới hạn?
Mẫu nhỏ hoặc p gần 0/1 có thể cho độ phủ thấp.


## Câu hỏi mở rộng theo từng nhóm thuật toán

### M1.1. Đặc trưng mẫu và dữ liệu nhóm: mục đích và cách chạy là gì?

Ước lượng vị trí và độ phân tán từ quan sát. `stats` dùng counts làm trọng số nếu có; `covariance` tâm hóa X và chia n−ddof.

**Công thức cần nhớ:** $\bar x=\sum x_i/n$, $S^2=\sum(x_i-\bar x)^2/n$, $s^2=\sum(x_i-\bar x)^2/(n-1)$.

### M1.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: [2,3,4,5,6,7,8] có mean=5, tổng lệch bình phương 28, S²=4, s²=28/6. Dữ liệu nhóm dùng trung điểm khoảng nên chỉ xấp xỉ.

np.var(ddof=0/1), np.cov; n=1 không có phương sai hiệu chỉnh. Giả định mẫu iid có phương sai hữu hạn để nói không chệch.

### M2.1. Khoảng tin cậy trung bình, tỷ lệ, phương sai: mục đích và cách chạy là gì?

Định lượng bất định khi ước lượng tham số. `ci` chọn phân vị theo kind, sigma và side. Một phía dùng α thay α/2 và cận vô hạn hoặc 0 theo miền.

**Công thức cần nhớ:** Mean biết σ: $\bar x\pm z_{1-\alpha/2}\sigma/\sqrt n$; chưa biết σ dùng t. Tỷ lệ Wald: $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$. Variance: $[(n-1)s^2/\chi^2_{1-\alpha/2},(n-1)s^2/\chi^2_{\alpha/2}]$.

### M2.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Với mẫu [2,...,8], mean 5, s=√(28/6), df=6; CI t 95% khoảng [3.002,6.998].

Mean t và variance cần giả định chuẩn để chính xác ở mẫu nhỏ; Wald xấp xỉ và có thể ra ngoài [0,1].

### M3.1. Độ phủ và tính chệch: mục đích và cách chạy là gì?

Kiểm tra tính chất thống kê bằng thí nghiệm lặp. `coverage` sinh mẫu chuẩn lặp; `advanced.coverage_sides` vector hóa 10000 lần cho 4 loại CI và 3 phía.

**Công thức cần nhớ:** $E(S^2)=(n-1)\sigma^2/n$; $E(s^2)=\sigma^2$. Coverage = số khoảng chứa tham số thật / số lần lặp.

### M3.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: Mức 95% với 10000 lần có độ lệch chuẩn tần suất khoảng √(.95·.05/10000)=0.00218.

So mức danh nghĩa và coverage thực; không ép kết quả đúng 95%. Vector hóa coverage không tự chứng minh hàm ci đúng mọi nhánh.

### M4.1. OLS: mục đích và cách chạy là gì?

Tìm đường hồi quy tối thiểu tổng sai số bình phương. `ols` dùng inverse Ch1; đa thức và nhiều biến biểu diễn bằng thêm cột đặc trưng. Ch3 có gradient và Hessian để kiểm chứng.

**Công thức cần nhớ:** $\hat w=(X^TX)^{-1}X^Ty$ khi X đủ hạng cột; đạo hàm SSE bằng 0.

### M4.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: x=1,2,3,4, y=3,5,7,9: w=(1,2), dự đoán khớp cả 4 quan sát.

np.linalg.lstsq/polyfit; phương trình chuẩn không dùng khi thiếu hạng nếu không xử lý thêm. SSE=0 trên mẫu không nói lên khả năng tổng quát.

### M5.1. MLE: mục đích và cách chạy là gì?

Chọn tham số làm dữ liệu quan sát có likelihood lớn nhất. `mle` trả tham số theo kind; Poisson dùng mean ở nhánh cuối. V3 đối chiếu normal bằng tối ưu số; V4 kiểm tra đa chiều và categorical.

**Công thức cần nhớ:** Normal: $\hat\mu=\bar x,\hat\sigma^2=S^2$; đa chiều: mean và covariance mẫu số n; categorical: $\hat p_j=N_j/n$; mũ: $\hat\lambda=1/\bar x$.

### M5.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: [2,...,8] cho μ=5, variance=4. Categorical [0,0,1,2] cho [0.5,0.25,0.25].

norm.fit trả sigma chứ không phải variance. Tối ưu đa chiều/categorical bằng số còn thiếu; hàm không validate đầy đủ tên phân phối.

### M6.1. MAP Beta–Bernoulli và Gaussian classifier: mục đích và cách chạy là gì?

Kết hợp tiên nghiệm, sau đó dùng ước lượng để phân lớp. `map_beta` xử lý nghiệm nội miền hoặc một số mode biên, báo lỗi khi không duy nhất/khó xác định. `gaussian_classifier` ước lượng mean,cov từng lớp, thêm 1e−6I, tính log Bayes.

**Công thức cần nhớ:** $p(\theta|D)\propto p(D|\theta)p(\theta)$; posterior Beta(m+α,n−m+β); mode nội miền $(m+α−1)/(n+α+β−2)$.

### M6.2. Em chứng minh kết quả đúng như thế nào? Có giới hạn gì?

Ví dụ độc lập: m=7,n=10, Beta(2,2): MLE=.7, MAP=8/12≈.6667. Với n=1000,m=700: MAP=701/1002≈.6996.

MAP tiến gần MLE khi n tăng với prior cố định; không dùng công thức mode nội miền nếu tham số posterior≤1. Gaussian cần covariance khả nghịch; ridge chỉ là ổn định số học.
