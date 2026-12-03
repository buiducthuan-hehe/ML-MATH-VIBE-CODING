# Cơ sở toán học — Chương 2

Hệ vector độc lập khi $Ac=0$ chỉ có c=0. Các cột pivot tạo cơ sở ảnh; rank-nullity: dim Im + dim Ker = số cột. Chuẩn $\|x\|_p=(\sum |x_i|^p)^{1/p}$, chuẩn Max là max|xᵢ|, Frobenius là căn tổng bình phương phần tử.

Gram–Schmidt: trừ hình chiếu lên các vector đã trực chuẩn rồi chia chuẩn. Đổi cơ sở: $P=B^{-1}S$, $[u]_B=P[u]_S$. Ma trận ánh xạ trong cơ sở mới $P^{-1}AP$ khi cùng không gian.

Trị riêng thỏa Av=λv; nghiệm đa thức det(A−λI)=0. Ma trận đối xứng thực có cơ sở riêng trực chuẩn: $A=QDQ^T$. Sylvester kiểm tra các định thức con chính đầu; Cholesky $A=LL^H$. PCA tâm hóa dữ liệu, tính covariance, chọn k vector riêng lớn nhất và chiếu; không fit PCA trên test.

## Liên kết mã
[`mlmath/ch2.py`](../../mlmath/ch2.py), [đặc tả](spec.md), [bài tập](exercises.md). Công thức là lý thuyết; không đồng nhất với việc mọi trường hợp đã được kiểm thử.
