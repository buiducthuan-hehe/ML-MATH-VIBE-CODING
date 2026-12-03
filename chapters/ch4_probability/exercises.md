# Hai bài tự đặt – Tổ hợp – xác suất

## Cơ bản
P(A)=[0.4,0.6], P(E|A)=[0.1,0.2]; P(E)=0.16; posterior=[0.25,0.75]. Mô phỏng 100000 lần.

## Ứng dụng ML
Categorical Naive Bayes: X=[[0],[0],[1],[1]], y=[0,0,1,1], z=[1], alpha=1; posterior=[0.25,0.75].

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `4`.


## Lời giải và oracle
### Bài cơ bản
P(E)=0.4·0.1+0.6·0.2=0.16. Bayes cho 0.04/0.16=0.25 và 0.12/0.16=0.75.

### Bài ML
Hai lớp prior 0.5; likelihood z=1 sau smoothing là 1/4 và 3/4. Chuẩn hóa cho posterior (0.25,0.75), dự đoán lớp 1.
