# Phân tích – Tổ hợp – xác suất

## Mục tiêu và phương pháp
Bayes chuẩn hóa tích prior và likelihood. Monte Carlo có sai số ngẫu nhiên. Hai phương án cùng kỳ vọng 2 nhưng phương sai 0 và 4; phương sai lớn hơn nghĩa là phân tán lớn hơn. CLT xấp xỉ phân phối trung bình mẫu bằng chuẩn khi n đủ lớn.

## Dữ liệu và kết quả
P(A)=[0.4,0.6], P(E|A)=[0.1,0.2]; P(E)=0.16; posterior=[0.25,0.75]. Mô phỏng 100000 lần.
Categorical Naive Bayes: X=[[0],[0],[1],[1]], y=[0,0,1,1], z=[1], alpha=1; posterior=[0.25,0.75].

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 5.55e-17 | PASS |
| monte_carlo | 0.00377 | PASS |
| ml | 1.11e-16 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch4_clt.png)

## Phản biện
Hiệp phương sai 0 không bảo đảm độc lập: X đối xứng quanh 0 và Y=X² là phản ví dụ.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.
