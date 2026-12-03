# Phân tích – Không gian vector

## Mục tiêu và phương pháp
Gram–Schmidt loại hình chiếu lên các vector đã chuẩn hóa. PCA tâm hóa dữ liệu, tính hiệp phương sai, dùng Jacobi tìm trị riêng rồi chiếu lên thành phần có phương sai lớn. Không gian nhân kiểm tra bằng A K=0.

## Dữ liệu và kết quả
B=[[1,1,0],[1,0,1],[0,1,1],[1,0,0]]. Trực chuẩn hóa các cột; QᵀQ=I3 và QQᵀB=B.
D=[[1,2],[2,4],[3,6],[4,8]]. PCA 1 chiều; phương sai riêng 25/3 và 0.

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 2.22e-16 | PASS |
| span | 4.44e-16 | PASS |
| ml | 1.78e-15 | PASS |
| kernel | 0 | PASS |
| diagonal_power | 2.13e-14 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch2_unit_balls.png)

## Phản biện
Vì sao ma trận đối xứng có cơ sở riêng trực chuẩn? Theo định lý phổ. Gram–Schmidt có thể mất trực giao do sai số làm tròn.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.


## Diễn giải khi báo cáo
Trừ lần lượt các hình chiếu cột B; oracle QᵀQ=I₃ và QQᵀB=B, không đòi Q duy nhất theo dấu. Tâm hóa D; covariance=[[5/3,10/3],[10/3,20/3]]. Trị riêng 25/3,0; hướng chính (1,2)/√5, tọa độ chiếu ±(1.5√5), ±(0.5√5) tùy dấu.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.


## Phân tích hình ảnh và kết quả thực tế

### Đọc hình cầu đơn vị
Mỗi đường là tập các điểm có chuẩn bằng 1. L1 nhọn ở trục, L2 tròn, L4 nằm giữa L2 và L∞, L∞ vuông. Đồ thị hiện dùng NumPy để dựng đường chuẩn tham khảo, không tự chứng minh `norms` đúng. PCA có eigenvalues 8.3333 và 0; dữ liệu hoàn toàn đồng tuyến nên chỉ cần một chiều. Sai số kiểm tra span 4.44×10⁻¹⁶ và QᵀQ 2.22×10⁻¹⁶ thuộc mức làm tròn double. V4 bổ sung ma trận [[2,1],[0,3]] có hai trị riêng 2 và 3, cùng kiểm tra đổi cơ sở độc lập.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.
