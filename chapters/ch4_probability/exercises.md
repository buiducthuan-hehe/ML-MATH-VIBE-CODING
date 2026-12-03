# Hai bài tự đặt – Tổ hợp – xác suất

## Cơ bản
P(A)=[0.4,0.6], P(E|A)=[0.1,0.2]; P(E)=0.16; posterior=[0.25,0.75]. Mô phỏng 100000 lần.

## Ứng dụng ML
Categorical Naive Bayes: X=[[0],[0],[1],[1]], y=[0,0,1,1], z=[1], alpha=1; posterior=[0.25,0.75].

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `4`.
