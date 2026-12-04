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


## Diễn giải khi báo cáo
P(E)=0.4·0.1+0.6·0.2=0.16. Bayes cho 0.04/0.16=0.25 và 0.12/0.16=0.75. Hai lớp prior 0.5; likelihood z=1 sau smoothing là 1/4 và 3/4. Chuẩn hóa cho posterior (0.25,0.75), dự đoán lớp 1.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.


## Phân tích hình ảnh và kết quả thực tế

### Đọc histogram và Monte Carlo
Histogram gồm 10.000 trung bình mẫu của phân phối mũ λ=1, mỗi mẫu n=30. Đường chuẩn đối chiếu có mean 1, độ lệch chuẩn 1/√30. Đây là CLT cho trung bình mẫu, không nói dữ liệu mũ ban đầu trở thành chuẩn. Posterior mô phỏng khoảng (0.25377,0.74623), lệch tối đa 0.00377 so Bayes. Với mẫu mũ, tần suất X≥3 khoảng 0.04937, cận Markov 1/3; tần suất |X−1|≥2 cũng khoảng 0.04937, cận Chebyshev 1/4. Hai cận hợp lệ nhưng lỏng. V4 có thêm LLN và siêu bội; xem HTML nâng cao.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.
