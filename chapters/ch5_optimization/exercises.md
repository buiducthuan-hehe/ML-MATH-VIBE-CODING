# Hai bài tự đặt – Tối ưu hóa

## Cơ bản
Max 3x+2y với x+y≤4, 2x+y≤5, x,y≥0. Thêm hai biến dư; nghiệm [1,3,0,0], giá trị max=9.

## Ứng dụng ML
Logistic L2 trên X=[[1,1],[1,2],[1,3],[1,4]], y=[0,0,1,1], lambda=0.1; đối chiếu scipy.optimize.minimize.

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `5`.


## Lời giải và oracle
### Bài cơ bản
Các đỉnh khả thi (0,0),(2.5,0),(1,3),(0,4); mục tiêu lần lượt 0,7.5,9,8. Nghiệm (1,3), hai biến dư 0.

### Bài ML
Dùng sigmoid, loss L2, gradient và Hessian từ logistic; Newton từ w=0; oracle minimize với cùng mục tiêu, không dùng accuracy làm chứng minh tối ưu.


## Lời giải chi tiết để báo cáo

### Bài 1 — lập dạng chuẩn
Đặt biến dư s1,s2≥0. Min −3x−2y, với x+y+s1=4; 2x+y+s2=5. A=[[1,1,1,0],[2,1,0,1]], b=[4,5], c=[−3,−2,0,0]. Giao hai đường ràng buộc cho x=1,y=3, cả hai slack bằng 0. So giá trị tại bốn đỉnh để chứng minh tối ưu.

### Bài 2 — Logistic từng bước
Tại w=0, logit đều 0, p=.5, loss=log(2)≈.693147. Phần dư p−y=(.5,.5,−.5,−.5). Gradient=[0,−.5]; Hessian=Xᵀdiag(.25)X/4+.1I. Newton giải hệ để tìm hướng, sau đó cập nhật và lặp. Đối chiếu nghiệm minimize cùng L2; không so với mô hình có quy ước penalty khác.

### Ví dụ bổ sung 5A — vận tải của thầy
| Kho | A | B | Thu giả | Tổng cung |
|---|---:|---:|---:|---:|
|C|800|0|200|1000|
|D|0|600|200|800|
|Tổng|800|600|400|1800|

Chi phí 800×50+600×40=64000 nghìn đồng. Tối ưu vì mỗi điểm thực được cấp từ kho rẻ nhất và đủ cung. Với thiếu hàng, nguồn giả phản ánh phần chưa đáp ứng, không phải hàng thật. Bấm 5A để thay cung/cầu.

### Ví dụ bổ sung 5B — thuyền đến đảo
D=[0,1]² được viết G=[[1,0],[0,1],[-1,0],[0,-1]], h=[1,1,0,0]. a=(3,2), nên mỗi tọa độ gần nhất trong [0,1] là 1. Khoảng cách √5≈2.23607. Mục tiêu QP là 2.5, khác khoảng cách. CVXOPT đối chiếu với phép chiếu hình học. Bấm 5B để thử vị trí trong miền (khoảng cách 0).
