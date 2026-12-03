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
