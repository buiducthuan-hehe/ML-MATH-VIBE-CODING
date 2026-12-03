# Cơ sở toán học — Chương 6

Trung bình mẫu $\bar x=\sum x_i/n$; phương sai MLE chia n, phương sai hiệu chỉnh chia n−1. Covariance mẫu từ dữ liệu tâm hóa. Bảng tần số dùng trọng số số đếm; bảng khoảng dùng trung điểm nên chỉ xấp xỉ dữ liệu thô.

CI trung bình: $\bar x\pm q s/\sqrt n$ với t nếu sigma chưa biết, Z nếu biết; CI phương sai dùng chi² với n−1 bậc tự do; tỷ lệ Wald dùng $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$. Một phía thay phân vị alpha/2 bằng alpha và chỉ giữ một cận. Độ phủ là tỷ lệ khoảng chứa tham số thật khi lặp lấy mẫu, không phải xác suất tham số cố định nằm trong một khoảng đã quan sát.

OLS tối thiểu hóa SSE. MLE cực đại likelihood (thường log-likelihood); chuẩn một chiều có μ̂=mean, σ̂²=variance chia n. Categorical p̂ᵢ=nᵢ/n; Poisson λ̂=mean; mũ λ̂=1/mean. MAP thêm log-prior; Beta–Bernoulli posterior Beta(m+α,n−m+β), mode trong miền (m+α−1)/(n+α+β−2) nếu hai tham số posterior >1. Gaussian classifier so sánh log posterior từng lớp.

## Liên kết mã
[`mlmath/ch6.py`](../../mlmath/ch6.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
