# Cơ sở toán học — Chương 4

Hoán vị n!, chỉnh hợp n!/(n−k)!, tổ hợp n!/[k!(n−k)!]. Xác suất đầy đủ $P(E)=\sum_i P(A_i)P(E|A_i)$; Bayes $P(A_i|E)=P(A_i)P(E|A_i)/P(E)$.

PMF là xác suất tại một giá trị rời rạc, PDF là mật độ liên tục, CDF là P(X≤x). Nhị thức: C(n,k)p^k(1−p)^(n−k); Poisson: exp(−λ)λ^k/k!; siêu bội: C(K,k)C(N−K,m−k)/C(N,m). Chuẩn, đều, mũ là phân phối liên tục. Với U đều (0,1), mẫu mũ −log(1−U)/λ.

E(X)=Σxp; Var=E(X²)−E(X)²; covariance=E[(X−μx)(Y−μy)]. Markov P(X≥a)≤E(X)/a với X không âm; Chebyshev P(|X−μ|≥k)≤σ²/k². LLN: trung bình mẫu hội tụ về kỳ vọng; CLT: phân phối trung bình mẫu xấp xỉ chuẩn dưới điều kiện thích hợp. Sinh chuẩn nhiều chiều qua μ+Lz, LLᵀ=C. Naive Bayes nhân xác suất có điều kiện theo giả định độc lập đặc trưng theo lớp, dùng log để ổn định.

## Liên kết mã
[`mlmath/ch4.py`](../../mlmath/ch4.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
