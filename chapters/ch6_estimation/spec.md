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
