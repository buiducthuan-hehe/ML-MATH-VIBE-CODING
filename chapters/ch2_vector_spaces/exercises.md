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


## Lời giải chi tiết để báo cáo

### Bài 1 — trực chuẩn từng cột
v1=(1,1,0,1), v2=(1,0,1,0), v3=(0,1,1,0). q1=v1/√3. Trừ hình chiếu của v2 lên q1: u2=(2/3,−1/3,1,−1/3), norm=√(5/3). Với v3 tiếp tục trừ hình chiếu lên q1 và q2; chuẩn hóa phần dư. Kết quả có ba cột trực chuẩn trong R⁴, kiểm tra QᵀQ=I3 và QQᵀB=B. Không so khớp từng dấu của Q với QR thư viện.

### Bài 2 — PCA từng bước
Mean=(2.5,5); dữ liệu tâm hóa gồm (−1.5,−3),(−0.5,−1),(0.5,1),(1.5,3). Chia tích ZᵀZ cho 3 ra covariance. Định thức bằng 0, trace=25/3, nên hai trị riêng 0 và 25/3. Chọn hướng v=(1,2)/√5. Tọa độ mới là [−1.5√5,−0.5√5,0.5√5,1.5√5] (có thể đổi toàn bộ dấu). Tỷ lệ phương sai giữ lại bằng 100% vì dữ liệu đồng tuyến; không suy rộng sang dữ liệu thật.
