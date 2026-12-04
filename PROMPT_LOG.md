# Nhật ký AI — bản ghi trung thực ban đầu
Công cụ: ChatGPT GPT-6.2. Yêu cầu người dùng thực tế: “cần làm nhanh nhma k đc cẩu thả nha phải chi tiết và đầy đủ yêu cầu của thầy, phải có các minh chứng dữ liệu nó hoạt đoạn như nào,....và phần demo của từng cái phải là html và thao tác chỉnh sửa thay số các thứ thì nó phải chạy theo”.
AI tạo mã khởi đầu, sau đó thực thi các ca demo và pytest.
- Ch4: chạy demo lần đầu lỗi `TypeError: sample() got multiple values for argument 'n'`. Nguyên nhân: kích thước mẫu và tham số số phép thử nhị thức cùng tên. Sửa tên kích thước mẫu thành size, chạy lại.
- Ch6: pytest phát hiện MLE normal FAIL: actual (5,4), oracle (5,2). Nguyên nhân scipy.stats.norm.fit trả độ lệch chuẩn, không phải phương sai. Sửa oracle thành (mu,sigma**2), không đổi thuật toán.
- Ch5: môi trường tạo artifact thiếu cvxopt; test QP skip. Cần cài và chạy lại trên máy người dùng.
Đây là hai lỗi thực tế trong phiên tạo mã, không phải prompt riêng giả định. Chưa có đủ hai prompt riêng/chương và một prompt sai/chương. Sinh viên cần tiếp tục ghi lịch sử thực tế theo mẫu sau.
## Mẫu cho lần làm tiếp theo
Mục tiêu / Prompt nguyên văn / Kết quả AI / Oracle và test / Nguyên nhân lỗi / Prompt sửa / Kết quả cuối / Bài học / Người thực hiện.

## Bổ sung chương 5 theo ảnh slide
Prompt thực tế: “à quên nói 2 bài ví dụ này của chương 5 cũng sẽ đưa vô này”. Thay mô hình vận tải cố định bằng mô hình tổng quát cân bằng tự động, thêm demo đa giác với oracle hình học. Chạy pytest: 52 passed, 1 skipped (CVXOPT). Đây là yêu cầu bổ sung thật, không phải prompt lỗi giả lập.

## V3 – bổ sung minh chứng
- Prompt thực tế của người dùng: “oke bắt đầu đi” (đồng ý kế hoạch bổ sung A/B/C, bài tự đặt và kiểm thử). Đây là một yêu cầu chung, không giả thành sáu prompt độc lập.
- Pilot: nhân hai ma trận, so sánh đáp án tính tay và NumPy; sai kích thước bị từ chối. Pilot thực hiện sau mã nền, trước các sửa đổi V3.
- Ch1/Ch2: thí nghiệm kernel với đầu vào list phát hiện TypeError tại np.result_type(a,float). Sửa bằng np.asarray(a) trước khi xác định dtype. Thêm test hồi quy list input; chạy lại thành công.
- Web: log người dùng ghi nhận WinError 10013 khi bind port 8000, 404 với query string, kết quả lẫn chương và WinError 10053 khi request bị ngắt. Giữ bản hotfix tuần tự; chưa xác nhận lại trình duyệt Windows.
- Kết quả thực nghiệm ghi trong outputs/evidence/results.json, không phải số liệu tự điền. Chưa đủ prompt riêng từng chương theo đề.

## V4 – rà soát bản xuất mã nguồn
Người dùng gửi ML_MATH_REVIEW_231123.txt theo yêu cầu kiểm tra trước đó; đây là dữ liệu đầu vào, không phải sáu prompt riêng. Rà soát thấy hàm trị riêng chỉ hỗ trợ đối xứng, kiểm chứng quy tắc chuỗi cũ không thể hiện tích Jacobian. Bổ sung advanced.py và tám test. Kết quả môi trường tạo bản vá: 68 passed, 1 skipped; HTML minh chứng bổ sung sinh thành công. Không giả lập lỗi AI hay prompt chưa từng dùng.


## V5 – tài liệu và Git
- Windows V4: log người dùng xác nhận 69 passed (2.33s và 2.25s); tạo outputs/advanced_evidence.html thành công.
- Ảnh GitHub xác nhận commit đầu tiên trên main sau V4. Người dùng báo đã chạy các lệnh tạo nhánh feat/final-completion; chưa tự đọc git log từ máy.
- Prompt thực tế: “oke chạy lệnh mục 4 r h lmj tiếp”. AI bổ sung tài liệu từ mã V4, không thay thuật toán. Đặc tả V5 là đặc tả hồi cứu.
- Không đủ dữ liệu để tính tổng số prompt toàn quá trình hoặc tỷ lệ đúng lần đầu; không tự đặt số. Các prompts.md là trích dẫn liên quan, không phải 12 prompt riêng đã hoàn thành.

## V5.1 — mở rộng tài liệu

Yêu cầu thực tế: “nó phải đúng yêu cầu của thầy mà nó cũng k đc sơ sài phải đầy đủ chi tiết còn dễ hiểu”. AI đọc tài liệu V5, đối chiếu mã V4 và kết quả JSON đã lưu, mở rộng lý thuyết, lời giải và diễn giải biểu đồ. Đây là prompt chung về tài liệu, không tính thành sáu prompt riêng. Không sửa thuật toán.
