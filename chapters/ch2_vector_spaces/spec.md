# Chương 2: Vector
Input: A,X,k,p.
Output: Cơ sở, Gram–Schmidt, trị riêng, PCA, Cholesky.
Oracle: Q.T@Q=I, np.linalg.eigh/cholesky.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: A=[[3,-2],[-2,3]]: trị riêng 1,5
- ML: X=[[1,1],[2,2],[3,3]]: PCA trị riêng 2,0

## Đặc tả thí nghiệm bổ sung
B=[[1,1,0],[1,0,1],[0,1,1],[1,0,0]]. Trực chuẩn hóa các cột; QᵀQ=I3 và QQᵀB=B.
D=[[1,2],[2,4],[3,6],[4,8]]. PCA 1 chiều; phương sai riêng 25/3 và 0.
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `basis(a)` | A gồm các vector cột → các cột độc lập ứng với pivot | rank(B)=rank(A), không gian sinh không đổi |
| `norms(x, p=2)` | x vector hoặc ma trận, p → euclid, maximum, lp, frobenius | np.linalg.norm; p≥1 hữu hạn, hiện chưa kiểm tra p |
| `change_basis(B, S, u)` | B,S cơ sở cột khả nghịch, u tọa độ theo S → P=B⁻¹S và Pu | BP=S, B(Pu)=Su |
| `gram_schmidt(a)` | A m×n độc lập cột → Q m×n trực chuẩn | QᵀQ=I, QQᵀA=A; hệ phụ thuộc báo lỗi |
| `kernel(a)` | A m×n → ma trận cơ sở Ker(A), n hàng | AK=0, dim Ker=n−rank; scipy.linalg.null_space |
| `characteristic(a)` | A vuông thực → hệ số det(A−λI) giảm dần | SymPy hoặc đánh giá tại λ; điều kiện số xấu có thể sai |
| `eigen_symmetric(a, tol=1e-10)` | A đối xứng thực → trị riêng tăng dần và vector riêng cột | AV=Vdiag(λ), VᵀV=I, np.linalg.eigh |
| `positive(a)` | A Hermitian → bool xác định dương | Sylvester: mọi định thức con chính đầu dương |
| `cholesky(a)` | A Hermitian xác định dương → L tam giác dưới | LLᴴ=A, np.linalg.cholesky |
| `pca(X, k=2)` | X n×d, 1≤k≤d, n≥2 → Z n×k, trị riêng, cơ sở | hiệp phương sai và np.linalg.eigh; hiện chưa chặn k sai |
| `eigenspaces(A, tol=1e-07)` | A thực vuông cấp 1–8 → danh sách (λ,V), có thể phức | AV=λV, np.linalg.eigvals; nghiệm bội và điều kiện xấu là giới hạn |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
