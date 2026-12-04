# Hai bài tự đặt – Ma trận – định thức

## Cơ bản
A=[[2,1,0,0],[0,3,1,0],[0,0,4,1],[0,0,0,5]]. Tính det=120 và rank=4 bằng khử hàng.

## Ứng dụng ML
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]. Giải phương trình chuẩn, w=[1,2].

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `1`.


## Lời giải và oracle
### Bài cơ bản
Ma trận tam giác trên nên det=2·3·4·5=120, bốn pivot khác 0 nên rank=4.

### Bài ML
XᵀX=[[4,10],[10,30]], Xᵀy=[24,70]. Giải hệ cho w=[1,2], dự đoán khớp y, SSE=0.


## Lời giải chi tiết để báo cáo

### Bài 1 — triển khai từng bước
A tam giác trên, các hàng lần lượt có pivot 2, 3, 4, 5. Không cần đổi hàng. Khi nhân các pivot thu 120; bốn cột pivot chứng minh rank 4. Nếu thay phần tử A44 bằng 0, kết quả dự kiến det=0 và rank=3. Đây là ca thử biến thể, chưa được ghi thành kết quả chạy riêng.

### Bài 2 — từ dữ liệu đến mô hình
| x | y | hàng của X | y dự đoán theo nghiệm tay |
|---:|---:|---|---:|
|1|3|[1,1]|3|
|2|5|[1,2]|5|
|3|7|[1,3]|7|
|4|9|[1,4]|9|

Hệ phương trình: 4w0+10w1=24; 10w0+30w1=70. Lấy phương trình thứ hai trừ 2.5 lần phương trình đầu: 5w1=10. Suy ra w1=2, w0=1. Đầu ra là vector dài 2, không phải bốn nhãn y. Đối chiếu nghiệm đóng và sai số SSE. `experiments.evidence` dùng inverse tự cài, không gọi hồi quy sklearn.
