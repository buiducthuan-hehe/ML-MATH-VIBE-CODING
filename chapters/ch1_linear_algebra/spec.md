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
