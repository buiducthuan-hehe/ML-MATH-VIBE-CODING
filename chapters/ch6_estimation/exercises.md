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
