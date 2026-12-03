# Hai bài tự đặt – Không gian vector

## Cơ bản
B=[[1,1,0],[1,0,1],[0,1,1],[1,0,0]]. Trực chuẩn hóa các cột; QᵀQ=I3 và QQᵀB=B.

## Ứng dụng ML
D=[[1,2],[2,4],[3,6],[4,8]]. PCA 1 chiều; phương sai riêng 25/3 và 0.

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `2`.


## Lời giải và oracle
### Bài cơ bản
Trừ lần lượt các hình chiếu cột B; oracle QᵀQ=I₃ và QQᵀB=B, không đòi Q duy nhất theo dấu.

### Bài ML
Tâm hóa D; covariance=[[5/3,10/3],[10/3,20/3]]. Trị riêng 25/3,0; hướng chính (1,2)/√5, tọa độ chiếu ±(1.5√5), ±(0.5√5) tùy dấu.
