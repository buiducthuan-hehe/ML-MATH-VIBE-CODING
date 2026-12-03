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
