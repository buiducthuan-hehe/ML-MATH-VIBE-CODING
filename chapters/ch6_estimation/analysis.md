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
