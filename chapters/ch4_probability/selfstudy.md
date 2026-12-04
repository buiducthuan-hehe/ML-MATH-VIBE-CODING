# CHƯƠNG 4 – TỔ HỢP VÀ XÁC SUẤT


## 1 Tổng hợp kiến thức

### 1.1. Hoán vị, chỉnh hợp và tổ hợp

Ba khái niệm này đều liên quan đến việc đếm số cách lựa chọn hoặc sắp xếp các phần tử.

- Hoán vị: sắp xếp toàn bộ các phần tử và có quan tâm đến thứ tự.
- Chỉnh hợp: chọn một số phần tử và có quan tâm đến thứ tự.
- Tổ hợp: chọn một số phần tử nhưng không quan tâm đến thứ tự.

Ví dụ, chọn hai sinh viên từ năm sinh viên để tham gia một nhóm là bài toán tổ hợp. Nếu hai sinh viên được chọn có vai trò trưởng nhóm và phó nhóm thì đây là bài toán chỉnh hợp.

### 1.2. Xác suất có điều kiện và định lý Bayes

Xác suất có điều kiện là xác suất xảy ra của một sự kiện khi đã biết một sự kiện khác xảy ra.

Công thức:

$$P(A|B)=\frac{P(A\cap B)}{P(B)}$$

Định lý Bayes cho phép cập nhật xác suất của một giả thuyết khi nhận được thông tin mới.

$$P(A|B)=\frac{P(B|A)P(A)}{P(B)}$$

Trong Machine Learning, công thức Bayes được ứng dụng vào các bài toán phân loại như phát hiện email spam, phân loại văn bản và dự đoán nhóm khách hàng.

### 1.3. Các phân phối xác suất

| Phân phối | Ý nghĩa | Ví dụ |
|---|---|---|
| Nhị thức | Số lần thành công trong n phép thử độc lập | Số sản phẩm lỗi trong một lô được mô hình hóa bằng các phép thử độc lập |
| Siêu bội | Lấy mẫu không hoàn lại | Chọn sản phẩm từ một lô hàng hữu hạn |
| Poisson | Số sự kiện xảy ra trong một khoảng xác định | Số đơn hàng đến trong một giờ |
| Chuẩn | Dữ liệu tập trung quanh trung bình theo dạng hình chuông | Sai số đo lường |
| Đều | Mật độ xác suất không đổi trong khoảng xác định | Sinh số ngẫu nhiên |
| Mũ | Thời gian chờ giữa các sự kiện của quá trình Poisson | Thời gian chờ đơn hàng tiếp theo |

Việc lựa chọn phân phối phải dựa trên đặc điểm và giả định của bài toán thực tế.

### 1.4. Kỳ vọng và phương sai

Kỳ vọng thể hiện giá trị trung bình lý thuyết của biến ngẫu nhiên.

$$E(X)=\sum_i x_i p_i$$

Phương sai thể hiện mức độ phân tán của dữ liệu quanh kỳ vọng.

$$Var(X)=E[(X-E(X))^2]$$

Hai biến ngẫu nhiên có thể có cùng kỳ vọng nhưng phương sai khác nhau. Biến có phương sai lớn hơn thường có mức độ phân tán lớn hơn.

### 2.5. Monte Carlo và luật số lớn

Monte Carlo là phương pháp sử dụng nhiều lần lấy mẫu ngẫu nhiên để xấp xỉ kết quả của bài toán.

Luật số lớn cho biết trong những điều kiện phù hợp, khi số lượng mẫu tăng lên thì trung bình mẫu sẽ tiến gần kỳ vọng lý thuyết.

Định lý giới hạn trung tâm giải thích vì sao phân phối chuẩn xuất hiện phổ biến: với các giả định phù hợp, tổng hoặc trung bình mẫu sau khi chuẩn hóa sẽ tiến gần phân phối chuẩn khi kích thước mẫu tăng.

Minh chứng trong project:

![Minh họa định lý giới hạn trung tâm](../../outputs/evidence/ch4_clt.png)

### 1.6. Vector ngẫu nhiên

Vector ngẫu nhiên gồm nhiều biến ngẫu nhiên được xét đồng thời.

Ma trận hiệp phương sai mô tả mức độ biến động của từng biến và mối liên hệ tuyến tính giữa các cặp biến.

Hệ số tương quan chuẩn hóa hiệp phương sai về khoảng từ -1 đến 1 khi phương sai của hai biến khác 0.

Kiến thức này được ứng dụng trong PCA, phân tích dữ liệu nhiều chiều và phân phối chuẩn nhiều chiều.

## 2. Liên hệ với mã nguồn project

| Hàm | Chức năng |
|---|---|
| `perm()` | Tính hoán vị hoặc chỉnh hợp |
| `comb()` | Tính tổ hợp |
| `bayes()` | Tính xác suất toàn phần và hậu nghiệm |
| `pdf()` | Tính mật độ hoặc khối xác suất |
| `cdf()` | Tính xác suất tích lũy |
| `sample()` | Sinh mẫu ngẫu nhiên |
| `joint()` | Phân tích phân phối đồng thời |
| `mvnormal()` | Sinh mẫu chuẩn nhiều chiều |
| `naive_bayes()` | Phân loại dựa trên xác suất |

Mã nguồn: [mlmath/ch4.py](../../mlmath/ch4.py).

## 3. Câu hỏi tự đặt và trả lời

### Câu 1. Khi nào sử dụng tổ hợp thay vì chỉnh hợp?

Khi chỉ quan tâm đến các phần tử được chọn mà không quan tâm thứ tự lựa chọn thì sử dụng tổ hợp.

### Câu 2. Định lý Bayes có tác dụng gì?

Bayes giúp cập nhật xác suất của một giả thuyết dựa trên thông tin hoặc bằng chứng mới.

### Câu 3. Phân phối nhị thức và siêu bội khác nhau như thế nào?

Nhị thức yêu cầu các phép thử độc lập với xác suất thành công không đổi. Siêu bội mô tả việc lấy mẫu không hoàn lại từ một tổng thể hữu hạn.

### Câu 4. Tại sao cần thực hiện nhiều lần mô phỏng Monte Carlo?

Nhiều lần mô phỏng giúp giảm ảnh hưởng của sai số ngẫu nhiên và thường giúp kết quả xấp xỉ ổn định hơn.

### Câu 5. Tại sao Naive Bayes thuộc nhóm thuật toán học có giám sát?

Vì thuật toán sử dụng dữ liệu có nhãn để ước lượng các xác suất, sau đó tính xác suất hậu nghiệm của từng lớp nhằm phân loại dữ liệu mới.

## 4. Kết luận tự học

Các nội dung cần nắm vững là cách lựa chọn phân phối xác suất phù hợp, ý nghĩa của kỳ vọng và phương sai, cách cập nhật xác suất bằng Bayes và vai trò của mô phỏng trong kiểm chứng toán học.

Thông qua việc đối chiếu công thức, mã Python và biểu đồ thực nghiệm, có thể hiểu rõ hơn mối liên hệ giữa lý thuyết xác suất và các thuật toán Machine Learning.