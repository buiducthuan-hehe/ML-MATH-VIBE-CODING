# Chương 5: Tối ưu
Input: x,lr,steps,cost.
Output: GD, Newton, LP, Lagrange, QP.
Oracle: Nghiệm đóng, scipy.optimize.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: f=x²+3y²: cực tiểu (0,0)
- ML: Logistic L2: đối chiếu scipy.optimize.minimize

## Ví dụ slide: vận tải đóng/mở
Input C (m×n), S (m), R (n), hữu hạn không âm, tối đa 20 kho và 20 điểm nhận. Min sum Cij Xij với Xij >= 0, tổng hàng = S, tổng cột = R. Nếu thiếu hàng thêm hàng giả, nếu dư thêm cột giả, chi phí giả 0. Dùng linprog theo đề. Oracle: nghiệm tay 2×2 và chứng nhận đối ngẫu, kiểm tra phần dư ràng buộc. Dữ liệu mẫu đề bài 1000,800 / 800,600, C=[[50,80],[100,40]], chi phí 64000 (nghìn đồng).

## Ví dụ slide: khoảng cách tới đa giác lồi
Input a (2,), G (m,2), h (m,), đa giác bị chặn, diện tích dương. Min 1/2 ||x-a||², Gx <= h; P=I, q=-a, c=aᵀa/2. CVXOPT ưu tiên; SciPy SLSQP chỉ là dự phòng nếu thiếu CVXOPT. Oracle hình học độc lập: liệt kê đỉnh khả thi, chiếu a lên mỗi cạnh và chọn điểm gần nhất (nếu a nằm trong miền thì x=a). Dữ liệu minh họa tự chọn: a=(3,2), hình vuông [0,1]²; x*=(1,1), khoảng cách sqrt(5).

## Đặc tả thí nghiệm bổ sung
Max 3x+2y với x+y≤4, 2x+y≤5, x,y≥0. Thêm hai biến dư; nghiệm [1,3,0,0], giá trị max=9.
Logistic L2 trên X=[[1,1],[1,2],[1,3],[1,4]], y=[0,0,1,1], lambda=0.1; đối chiếu scipy.optimize.minimize.
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.
