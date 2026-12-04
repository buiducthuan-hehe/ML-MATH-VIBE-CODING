# Hai bài tự đặt – Đặc trưng mẫu – ước lượng

## Cơ bản
Dữ liệu [2,3,4,5,6,7,8], trung bình 5; mô phỏng độ phủ 10000 mẫu chuẩn n=30.

## Ứng dụng ML
OLS X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]; w=[1,2].

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `6`.


## Lời giải và oracle
### Bài cơ bản
Mean=35/7=5; tổng bình phương lệch=28, variance MLE=4, hiệu chỉnh=28/6. Mô phỏng 10000 mẫu n=30 để đánh giá độ phủ.

### Bài ML
Giải phương trình chuẩn cho w=[1,2], ŷ=1+2x; SSE=0. Đối chiếu lstsq và nghiệm tính tay.


## Lời giải chi tiết để báo cáo

### Bài 1 — từ mẫu thô đến CI
| xi | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| xi−5 |−3|−2|−1|0|1|2|3|
| (xi−5)² |9|4|1|0|1|4|9|

Tổng 28, chia 7 được 4; chia 6 được 4.6667. CI trung bình t với df=6: 5±2.4469√(4.6667/7)≈[3.002,6.998]. Độ phủ kiểm tra bằng 10.000 mẫu độc lập n=30, không phải lấy lại 10.000 lần từ 7 số này. Đếm khoảng chứa μ=0 của phân phối mô phỏng.

### Bài 2 — OLS và đánh giá
Từ XᵀX=[[4,10],[10,30]], Xᵀy=[24,70], giải cho w=(1,2). Dự đoán ŷ=(3,5,7,9), phần dư 0. Mô hình hoàn hảo trên dữ liệu tổng hợp đúng đường thẳng; không được báo cáo là chính xác 100% ngoài thực tế. Đối chiếu `np.linalg.lstsq` hoặc nghiệm tay.
