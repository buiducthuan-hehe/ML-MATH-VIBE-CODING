# Chương 3: Giải tích
Input: x,delta,X,y.
Output: Gradient, Hessian, Jacobian, Taylor.
Oracle: Công thức giải tích và sai phân.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: f=x²-2xy+2y² tại (1,2): gradient=(-2,6)
- ML: X=I, y=[1,2], w=[2,4]: gradient=[2,4]

## Đặc tả thí nghiệm bổ sung
f(x,y)=exp(x)+y³ tại (0.4,0.6); Hessian=diag(exp(0.4),3.6).
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9], w=[0,0]; gradient SSE=[-48,-140].
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `gradient(f, x, h=1e-05, central=True)` | f vô hướng, x ndarray, h>0, central → gradient cùng shape x | đạo hàm giải tích, sai phân tiến/trung tâm |
| `jacobian(f, x, h=1e-05)` | f vector, x vector 1D, h>0 → J với cột là đạo hàm theo từng biến | so sánh ma trận hệ số; x không phải vector là ngoài hợp đồng |
| `hessian(f, x, h=0.0001)` | f vô hướng, x vector → ma trận đạo hàm bậc 2 | H giải tích, đối xứng gần đúng |
| `derivative_cases()` | không đối số → 8 bộ (tên,f,x,gradient giải tích) | test_derivatives đối chiếu sai phân; det chỉ tại X khả nghịch |
| `taylor(f, x, z, order=2)` | f, tâm x, điểm z, order 1 hoặc 2 → xấp xỉ vô hướng | so sánh f(z), giảm khoảng cách tới tâm; hiện không validate order |
| `loss(X, y, w)` | X n×d, y n, w d → SSE | tính tay tổng bình phương phần dư |
| `loss_grad(X, y, w)` | X,y,w → vector 2Xᵀ(Xw−y) | gradient số |
| `loss_hessian(X)` | X → 2XᵀX | Hessian số, bán xác định dương |
| `chain_product(x)` | x∈R³ → J giải tích, J số, gradient tích giải tích, gradient số | JgJf, sai phân; kiểm thử 3 điểm |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
