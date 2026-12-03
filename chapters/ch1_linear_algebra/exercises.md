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
