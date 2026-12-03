# Phân tích – Tối ưu hóa

## Mục tiêu và phương pháp
GD đi ngược gradient, Newton dùng Hessian; backtracking giảm bước khi điều kiện Armijo không thỏa. Newton đạt nghiệm trong một bước ở ví dụ toàn phương, không phải mọi bài. Vận tải dùng biến giả và đối ngẫu kiểm tra tối ưu; QP dùng CVXOPT khi có.

## Dữ liệu và kết quả
Max 3x+2y với x+y≤4, 2x+y≤5, x,y≥0. Thêm hai biến dư; nghiệm [1,3,0,0], giá trị max=9.
Logistic L2 trên X=[[1,1],[1,2],[1,3],[1,4]], y=[0,0,1,1], lambda=0.1; đối chiếu scipy.optimize.minimize.

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 0 | PASS |
| slide_transport | 0 | PASS |
| ml | 4.32e-09 | PASS |
| lagrange | 4.44e-16 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch5_contours.png)

## Phản biện
Hàm lồi có mọi cực tiểu địa phương là toàn cục. Newton tốn chi phí tính và giải hệ Hessian.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.


## Diễn giải khi báo cáo
Các đỉnh khả thi (0,0),(2.5,0),(1,3),(0,4); mục tiêu lần lượt 0,7.5,9,8. Nghiệm (1,3), hai biến dư 0. Dùng sigmoid, loss L2, gradient và Hessian từ logistic; Newton từ w=0; oracle minimize với cùng mục tiêu, không dùng accuracy làm chứng minh tối ưu.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.


## Phân tích hình ảnh và kết quả thực tế

### Đọc quỹ đạo hội tụ
Mỗi đường đồng mức biểu diễn cùng giá trị f=x²+3y². Các phương pháp xuất phát (4,−3), mục tiêu (0,0). GD cố định 82 bước, giảm dần 200 bước (chạm giới hạn), backtracking 82, momentum 52, Newton 1. Loss cuối tương ứng khoảng 2.05e−15, 2.76e−8, 2.05e−15, 7.82e−16 và 0. Không kết luận Newton luôn nhanh nhất về thời gian hoặc momentum luôn cải thiện. Vận tải kiểm tra dual gap và dư ràng buộc; QP kiểm tra khoảng cách và oracle hình học. Xem hai demo 5A/5B; bộ test Windows có test_qp PASS.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.
