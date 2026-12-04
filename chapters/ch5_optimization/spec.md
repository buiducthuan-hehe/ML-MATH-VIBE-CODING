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


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `convex(f, dim=2, seed=42)` | f,dim,seed → kết quả Jensen và Hessian tại 30 mẫu | phản ví dụ có thể bác bỏ; pass không chứng minh toàn cục |
| `optimize(f, g, x, lr=0.1, steps=200, mode='fixed', momentum=0, H=None, tol=1e-07)` | f,g,x,lr,steps,mode,momentum,H,tol → nghiệm, path, loss | nghiệm đóng, scipy.optimize.minimize; H cung cấp thì dùng Newton; kiểm tra hội tụ không chỉ số vòng lặp |
| `lp(c, A, b)` | c,A,b → nghiệm, mục tiêu, dư Ax−b; x≥0 | linprog được đề cho phép; nghiệm tính tay, ràng buộc |
| `lagrange(Q, c, A, b)` | Q,c,A,b → x tối ưu KKT cho ½xᵀQx+cᵀx, Ax=b | nghiệm giải tích và minimize; KKT khả nghịch, Q lồi |
| `qp(point, G, h)` | point,G,h → điểm tối ưu ½‖x−point‖², Gx≤h | CVXOPT; nghiệm hình học và vi phạm ràng buộc |
| `logistic(X, y, l2=0.1)` | X,y∈{0,1},l2 → (f,g,H) của logistic L2 | gradient checking; scipy.optimize.minimize |
| `transport(cost, supply, demand)` | C m×n,S m,R n không âm → kế hoạch cân bằng, chi phí, kiểm chứng | cung/cầu, khoảng cách đối ngẫu, nghiệm tính tay; dummy không là tuyến vận chuyển thật |
| `nearest_polygon(point, G, h)` | a 2D,G m×2,h m → điểm gần nhất, khoảng cách, đỉnh, oracle, sai số | chiếu lên cạnh độc lập; cần đa giác lồi bị chặn, diện tích dương; CVXOPT, dự phòng SciPy nếu thiếu |
| `ascent(f, g, x, lr=0.1, steps=1000, tol=1e-08)` | f,g,x,lr,steps,tol → nghiệm,path,giá trị f | tối ưu −f; kiểm tra mục tiêu không giảm và nghiệm đóng |
| `convex_examples()` | không đối số → 6 hàm, nhãn lý thuyết, kiểm tra mẫu | Hessian giải tích của từng hàm |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
