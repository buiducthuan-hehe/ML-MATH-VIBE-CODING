# Phân tích – Đặc trưng mẫu – ước lượng

## Mục tiêu và phương pháp
MLE chuẩn cho phương sai dùng mẫu số n nên chệch, hiệu chỉnh dùng n−1. MAP Beta–Bernoulli kết hợp tiên nghiệm; khi n tăng với tỷ lệ thành công 0.7, MAP tiến tới MLE. CI Wald tỷ lệ có độ phủ thực nghiệm thấp hơn 95%, không nên che sai lệch.

## Dữ liệu và kết quả
Dữ liệu [2,3,4,5,6,7,8], trung bình 5; mô phỏng độ phủ 10000 mẫu chuẩn n=30.
OLS X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9]; w=[1,2].

| Phép kiểm chứng | Sai số tuyệt đối lớn nhất | Trạng thái |
|---|---:|---|
| basic | 0 | PASS |
| ml | 7.11e-15 | PASS |
| mle_numeric | 2.64e-06 | PASS |

![Biểu đồ thực nghiệm](../../outputs/evidence/ch6_map.png)

## Phản biện
MLE tối đa hóa likelihood, MAP tối đa hóa posterior. Beta(1,1) đều nên MAP trùng MLE trong trường hợp nghiệm duy nhất.

## Giới hạn
Kết quả trên dữ liệu nhỏ tổng hợp, không chứng minh mọi đầu vào đều đúng. Xem JSON đầy đủ, kiểm thử biên và ghi nhận các lỗi thật trong PROMPT_LOG.md. Sinh viên cần tự đọc và diễn giải lại khi vấn đáp.


## Diễn giải khi báo cáo
Mean=35/7=5; tổng bình phương lệch=28, variance MLE=4, hiệu chỉnh=28/6. Mô phỏng 10000 mẫu n=30 để đánh giá độ phủ. Giải phương trình chuẩn cho w=[1,2], ŷ=1+2x; SSE=0. Đối chiếu lstsq và nghiệm tính tay.

Báo cáo HTML: [minh chứng](../../outputs/evidence_report.html), [bổ sung V4](../../outputs/advanced_evidence.html). Kết quả Windows V4: 69 test PASS (log `outputs/pytest_v4.txt`, 2.25 giây); đây là kết quả toàn project, không phải 69 test riêng chương này. Các số đo thời gian có thể thay đổi khi chạy lại.


## Phân tích hình ảnh và kết quả thực tế

### Đọc MAP và độ phủ
Trục ngang logarit là n=10,100,1000; prior Beta(2,2) cố định, tỷ lệ thành công .7. MAP lần lượt .66667,.69608,.69960 tiến về MLE .7. Với 10.000 mẫu lặp, độ phủ mean Z=95.07%, mean t=95.30%, variance=94.63%, Wald=93.14%. Wald có sai lệch đáng kể hơn và không được coi là chính xác ở mọi n. V4 bổ sung một phía; xem bảng trong advanced_evidence.html. Kết quả MLE normal đối chiếu tối ưu số lệch tối đa 2.64×10⁻⁶ (dung sai riêng 1e−4). Không nhầm sigma với sigma².

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.
