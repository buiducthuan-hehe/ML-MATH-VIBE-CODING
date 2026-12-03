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
