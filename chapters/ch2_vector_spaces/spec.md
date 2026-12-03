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
