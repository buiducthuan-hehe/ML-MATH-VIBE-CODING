# Chương 1: Ma trận
Input: A,B,k.
Output: Định thức, nghịch đảo, rank, phép toán.
Oracle: np.linalg.det/inv/matrix_rank; A A^-1=I.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: A=[[1,2],[3,4]]: det=-2, rank=2
- ML: X=[[1,1],[1,2],[1,3]], y=[3,5,7]: OLS=[1,2]

## Đặc tả thí nghiệm bổ sung
A=[[2,1,0,0],[0,3,1,0],[0,0,4,1],[0,0,0,5]]. Tính det=120 và rank=4 bằng khử hàng.
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]. Giải phương trình chuẩn, w=[1,2].
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `matrix(a)` | A dạng 2 chiều → ndarray; giữ dtype | ndim=2; hiện dùng assert, không đảm bảo kiểm tra hữu hạn |
| `transpose(a, conjugate=False)` | A m×n, conjugate → n×m; nếu conjugate lấy liên hợp | A.T hoặc A.conj().T |
| `add(a, b)` | A,B cùng shape → A+B | NumPy cộng; sai shape phải lỗi |
| `multiply(a, b)` | A m×k, B k×n → C m×n; tổng tích từng hàng/cột | A @ B chỉ trong oracle; kiểm tra shape |
| `square(a)` | A → A vuông | kiểm tra số hàng bằng số cột |
| `power(a, k)` | A vuông, k nguyên → A^k | np.linalg.matrix_power; k âm cần khả nghịch, hiện int(k) có thể cắt số lẻ |
| `rref(a, tol=1e-10)` | A m×n, tol → (R,pivot columns) | RREF tính tay; pivot lớn nhất; ngưỡng tuyệt đối có giới hạn |
| `rank(a)` | A → số pivot | np.linalg.matrix_rank với dung sai tương thích |
| `inverse(a)` | A n×n → nghịch đảo qua [A∣I] | A A⁻¹≈I, np.linalg.inv; suy biến báo lỗi |
| `det_laplace(a)` | A vuông → định thức bằng khai triển đệ quy | np.linalg.det; chỉ dùng n nhỏ |
| `det_elim(a)` | A vuông → định thức qua khử hàng và đổi dấu | np.linalg.det; pivot 0 trả 0 |
| `inverse_adj(a)` | A vuông → adj(A)/det(A) | np.linalg.inv; ngưỡng det tuyệt đối có thể loại ma trận nhỏ nhưng khả nghịch |
| `kinds(a)` | A → từ điển echelon, upper, lower, diagonal, symmetric, hermitian | ví dụ tính tay và phép chuyển vị; dung sai tuyệt đối |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
