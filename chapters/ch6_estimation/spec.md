# Chương 6: Ước lượng
Input: x,confidence,n,reps,X,y.
Output: CI, OLS, MLE, MAP.
Oracle: scipy.stats, numpy.var/lstsq.
Ràng buộc: kích thước hợp lệ, số hữu hạn, xử lý trường hợp biên; chi tiết từng hàm cần bổ sung.
## Bài tự đặt đề xuất
- Cơ bản: x=[1,2,3]: mean=2, variance hiệu chỉnh=1
- ML: X=[[1,1],[1,2],[1,3]], y=[3,5,7]: OLS=[1,2]

## Đặc tả thí nghiệm bổ sung
Dữ liệu [2,3,4,5,6,7,8], trung bình 5; mô phỏng độ phủ 10000 mẫu chuẩn n=30.
OLS X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]; w=[1,2].
Đầu vào là dữ liệu số cụ thể ở trên; đầu ra là actual, oracle, max_error, passed. Oracle tính tay hoặc thư viện độc lập. So sánh np.allclose; dung sai mặc định 1e-6, mô phỏng Monte Carlo dùng dung sai riêng. Không sử dụng kết quả hàm đang kiểm tra để tạo đáp án.


## Hợp đồng từng hàm (rà soát sau khi có mã)
Không phải đặc tả được lập trước mã ban đầu. Dữ liệu phải hữu hạn, shape đúng; điều kiện nêu ở đây là hợp đồng sử dụng, không phải mọi điều kiện đã được kiểm tra trong code.

| Hàm | Input → Output / thuật toán | Oracle / giới hạn |
|---|---|---|
| `stats(x, counts=None)` | x vector, counts tùy chọn → n,mean,var,var_unbiased,std | np.var(ddof=0/1); n>1, số đếm không âm; chưa validate toàn diện |
| `covariance(X, ddof=1)` | X n×d,ddof → C d×d | np.cov; n>ddof |
| `ci(x, confidence=0.95, kind='mean', sigma=None, side='two')` | x,confidence,kind, sigma,side → [lower,upper] | phân vị Z/t/chi²; side two/lower/upper; Wald cho tỷ lệ chỉ xấp xỉ, cận có thể ngoài [0,1] |
| `coverage(n=20, reps=10000, confidence=0.95, seed=42)` | n,reps,confidence,seed → độ phủ mean t, trung bình phương sai chệch/hiệu chỉnh | chuẩn N(0,1), lặp 10000 mặc định |
| `ols(X, y)` | X n×d hạng cột đầy đủ,y n → w d | np.linalg.lstsq; phương trình chuẩn làm xấu condition number |
| `mle(x, kind='normal')` | x,kind → mean/variance hoặc vector tham số | normal, multivariate, categorical, exponential; nhánh cuối mean phù hợp Poisson nhưng không validate tên; categorical thứ tự lớp tăng dần |
| `map_beta(m, n, a, b)` | m thành công,n thử,a,b>0 → mode posterior Beta | công thức đóng hoặc biên; không duy nhất báo lỗi |
| `gaussian_classifier(X, y, z)` | X,y,z → nhãn lớp dự đoán | log Bayes với covariance cộng 1e−6 I; dữ liệu nhỏ, không suy rộng accuracy |
| `coverage_sides(n=30, reps=10000, seed=42, confidence=0.95)` | n,reps,seed,confidence → độ phủ 4 loại CI × 3 phía | mô phỏng vector hóa, không phải test trực tiếp mọi nhánh ci |

Definition of Done: kiểm chứng độc lập, test biên, ghi log thật; xem `../../flow/checklist.md`.


## Quy trình thực thi và cổng chất lượng

1. Chuẩn bị đầu vào đúng shape và miền tham số trong bảng.
2. Xác định Oracle độc lập trước khi chạy ca kiểm thử mới.
3. Gọi hàm Python, lưu kết quả thực tế và so sánh.
4. Nếu không khớp, phân biệt lỗi công thức, lỗi số học, lỗi giao diện và lỗi Oracle; không sửa đáp án chỉ để test pass.
5. Đọc lại kết quả và giới hạn; liên kết tới log thật.

Các bước chi tiết riêng từng nhóm hàm và ví dụ tính tay: [theory.md](theory.md).
