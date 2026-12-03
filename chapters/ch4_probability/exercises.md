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


## Lời giải chi tiết để báo cáo

### Bài 1 — Bayes và mô phỏng
Giả sử A1,A2 là hai nguồn tạo dữ liệu; E là sự kiện quan sát. Trong 100 trường hợp kỳ vọng có 40 từ A1 và 60 từ A2; trong đó lần lượt 4 và 12 thuộc E. Tổng 16, nên P(A1|E)=4/16. Mô phỏng 100.000 lần: chọn nguồn theo prior, sinh U đều, đánh dấu E nếu U nhỏ hơn likelihood tương ứng. Chỉ đếm nguồn trong các mẫu thuộc E. Không chia số mẫu E của từng nguồn cho 100.000 khi tính posterior.

### Bài 2 — Naive Bayes
N0=N1=2, K=2. Với z=1, P(z|0)=(0+1)/(2+2)=1/4 và P(z|1)=(2+1)/(2+2)=3/4. Nhân prior .5 cho score .125,.375. Chia tổng .5 thu posterior .25,.75. Hàm trả nhãn 1 và vector xác suất theo thứ tự lớp tăng dần. Không phải phép kiểm tra accuracy trên tập test.
