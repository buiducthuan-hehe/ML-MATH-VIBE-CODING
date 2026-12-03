# Cơ sở toán học — Chương 5

Tối ưu tìm min/max hàm mục tiêu dưới ràng buộc. Hàm lồi thỏa $f(tx+(1-t)y)\le tf(x)+(1-t)f(y)$; với hàm hai lần khả vi trên miền lồi, Hessian bán xác định dương là tiêu chuẩn lồi, xác định dương là điều kiện đủ cho lồi chặt. Kiểm tra mẫu không phải chứng minh.

LP: min cᵀx, Ax=b, x≥0; thêm biến dư cho bất đẳng thức. Vận tải: min Σcᵢⱼxᵢⱼ với tổng hàng là cung, tổng cột là cầu; cân bằng bằng điểm giả chi phí 0. QP: min ½xᵀPx+qᵀx dưới Gx≤h; chiếu điểm a dùng P=I,q=−a.

GD: x←x−ηg, momentum tích lũy hướng; Newton: x←x−ηH⁻¹g. Backtracking giảm η đến khi đủ giảm. Ascent đổi dấu mục tiêu. Lagrange: giải hệ KKT cho ràng buộc đẳng thức. Logistic L2 dùng loss logaddexp ổn định và gradient $X^T(p-y)/n+\lambda w$.

## Liên kết mã
[`mlmath/ch5.py`](../../mlmath/ch5.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
