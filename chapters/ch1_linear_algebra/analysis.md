# Phân tích – Ma trận – định thức

## Mục tiêu và phương pháp
Định thức Laplace mở rộng theo hàng, số phép tính tăng rất nhanh; khử Gauss dùng pivot và theo dõi dấu. Hạng là số pivot. Nghịch đảo kiểm tra tích với I; ma trận gần suy biến có số điều kiện khoảng 4e8 nên sai số dư nhỏ không bảo đảm sai số nghiệm nhỏ.

## Dữ liệu và kết quả
A=[[2,1,0,0],[0,3,1,0],[0,0,4,1],[0,0,0,5]]. Tính det=120 và rank=4 bằng khử hàng.
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]. Giải phương trình chuẩn, w=[1,2].

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 0 | PASS |
| ml | 7.11e-15 | PASS |
| near_singular | 6.96e-17 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch1_benchmark.png)

## Phản biện
Vì sao đổi hàng đổi dấu định thức? Vì tính phản đối xứng. Pivot lớn hạn chế khuếch đại sai số.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.


## Diễn giải khi báo cáo
Ma trận tam giác trên nên det=2·3·4·5=120, bốn pivot khác 0 nên rank=4. XᵀX=[[4,10],[10,30]], Xᵀy=[24,70]. Giải hệ cho w=[1,2], dự đoán khớp y, SSE=0.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.
