# Chương 4: Xác suất
Input: prior,likelihood,n,seed.
Output: Bayes, phân phối, mô phỏng.
Oracle: scipy.stats, tổng xác suất=1.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: prior=[.5,.5], likelihood=[.2,.8]: posterior=[.2,.8]
- ML: Naive Bayes X=[[0],[0],[1],[1]], y=[0,0,1,1], z=[1]: lớp 1

## Đặc tả thí nghiệm bổ sung
P(A)=[0.4,0.6], P(E|A)=[0.1,0.2]; P(E)=0.16; posterior=[0.25,0.75]. Mô phỏng 100000 lần.
Categorical Naive Bayes: X=[[0],[0],[1],[1]], y=[0,0,1,1], z=[1], alpha=1; posterior=[0.25,0.75].
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `perm(n, k=None)` | n,k nguyên không âm → chỉnh hợp, k=None là hoán vị | math.perm/factorial; ngoài 0≤k≤n trả 0 |
| `comb(n, k)` | n,k nguyên → tổ hợp | math.comb; ngoài miền trả 0 |
| `bayes(prior, likelihood)` | prior,likelihood vector cùng độ dài → (P(E), posterior) | tổng posterior=1; xác suất hợp lệ cần người gọi kiểm tra |
| `pdf(name, x, **p)` | name,x, tham số phân phối → mật độ hoặc khối lượng | scipy.stats; tên hợp lệ normal/uniform/exponential/binomial/poisson/hypergeometric; miền tham số chưa được kiểm tra toàn diện |
| `cdf(name, x, **p)` | name,x, tham số → xác suất tích lũy | scipy.stats.cdf; hỗ trợ các tên trên |
| `sample(name, size, seed=42, **p)` | name,size,seed, tham số → mẫu ngẫu nhiên | đều/mũ dùng biến đổi ngược; normal/binomial/poisson dùng RNG NumPy; không gọi hàm này cho siêu bội (nhánh mặc định Poisson) |
| `discrete(x, p)` | x,p vector, p tổng 1 → mean,var,mode,median | tính tay; mode chọn một giá trị nếu đồng hạng |
| `joint(x, y, P)` | x,y,P bảng phân phối đồng thời → biên, moment, cov,corr, E(Y∣X), min_s | tổng hàng/cột; corr không xác định nếu phương sai 0 |
| `mvnormal(mu, C, n, seed=42)` | mu d,C d×d xác định dương,n,seed → mẫu n×d | trung bình/hiệp phương sai mẫu hội tụ; dùng Cholesky chương 2 |
| `naive_bayes(X, y, z, alpha=1)` | X n×d categorical,y n,z d,alpha>0 → nhãn, xác suất lớp | tính tay với Laplace; giá trị mới có thể mở rộng số hạng mẫu số |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
