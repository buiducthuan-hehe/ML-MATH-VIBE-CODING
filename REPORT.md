# BÁO CÁO BÀI TẬP LỚN

**TRƯỜNG ĐẠI HỌC GIAO THÔNG VẬN TẢI TP. HỒ CHÍ MINH (UTH)**

## Lập trình Phương pháp toán cho Máy học bằng Python với Vibe Coding

**Tên sản phẩm:** ML Math Studio — thư viện toán học và phòng thí nghiệm tương tác

| Thông tin | Nội dung |
|---|---|
| Học phần | Phương pháp toán cho Máy học |
| Giảng viên | Điền theo thông tin lớp |
| Lớp / nhóm | Điền theo đăng ký thực tế |
| Kho mã | [ML-MATH-VIBE-CODING](https://github.com/buiducthuan-hehe/ML-MATH-VIBE-CODING) |
| Phiên bản tài liệu | Tổng hợp V6, dựa trên mã nguồn V4 và tài liệu V5.1 |
| Môi trường đã xác nhận | Windows, Python 3.13.14, pytest 9.2.0 (log V4) |

### Thành viên và mức độ tham gia

| STT | Họ tên | MSSV | Công việc thực tế | Tỷ lệ theo quy định của giảng viên |
|---|---|---|---|---|
| 1 | Điền | Điền | Điền | Điền |
| 2 | Điền | Điền | Điền | Điền |
| 3 | Điền | Điền | Điền | Điền |

Bổ sung hoặc bỏ dòng theo số thành viên thực tế; đề yêu cầu nhóm 3–5 sinh viên. Không suy diễn tỷ lệ đóng góp từ số commit. Nếu thực hiện cá nhân, cần xác nhận với giảng viên về ngoại lệ.

> **Phạm vi báo cáo:** Tổng hợp lý thuyết, cài đặt, bài tập, kiểm thử và minh chứng đã có. Kết quả số lấy từ bản lưu thực nghiệm và log người dùng đã cung cấp; không phải tất cả đều được đo trên cùng máy. Các yêu cầu còn thiếu được ghi rõ ở cuối. Đây là bản Markdown phục vụ đọc trên GitHub và chỉnh sửa, không khẳng định thay thế PDF bắt buộc trong đề gốc.

## Mục lục

- [1. Tổng quan đề tài](#1-tổng-quan-đề-tài)
- [2. Kiến trúc và môi trường](#2-kiến-trúc-và-môi-trường)
- [3. Phần A — Quy trình Vibe Coding](#3-phần-a--quy-trình-vibe-coding)
- [4. Phần B — Sáu chương](#4-phần-b--sáu-chương)
- [5. Phần C — Tích hợp ML](#5-phần-c--tích-hợp-ml)
- [6. Kiểm thử và minh chứng](#6-kiểm-thử-và-minh-chứng)
- [7. Hướng dẫn chạy và trình diễn](#7-hướng-dẫn-chạy-và-trình-diễn)
- [8. Phản tư Vibe Coding](#8-phản-tư-vibe-coding)
- [9. Đối chiếu yêu cầu và kết luận](#9-đối-chiếu-yêu-cầu-và-kết-luận)

## 1. Tổng quan đề tài

Machine Learning dựa trên đại số tuyến tính để biểu diễn dữ liệu, giải tích để tính hướng cập nhật, xác suất để mô hình hóa bất định, tối ưu hóa để tìm tham số và thống kê để ước lượng. Bài tập lớn hiện thực các nền tảng đó thành hàm Python có thể kiểm chứng, thay vì chỉ gọi mô hình có sẵn.

### 1.1. Mục tiêu và phạm vi

- Tổ chức quy trình Vibe Coding có đặc tả, oracle độc lập, kiểm thử và nhật ký sửa lỗi.
- Tự cài các phương pháp toán của sáu chương theo đề; dùng thư viện chuẩn để đối chiếu, ngoại trừ những bài LP/QP được phép dùng bộ giải.
- Thực hiện 12 bài tự đặt (mỗi chương một bài cơ bản và một bài ứng dụng ML), thêm hai ví dụ vận tải và đa giác lồi của Chương 5.
- Cung cấp HTML tương tác với kết quả tính từ Python, báo cáo thực nghiệm có biểu đồ và kết quả kiểm thử.

### 1.2. Dữ liệu và phương pháp đánh giá

Dữ liệu trong project là ma trận nhỏ, vector, bảng xác suất và mẫu tổng hợp; không phải dữ liệu doanh nghiệp hay dataset thu thập thực tế. Mô phỏng sử dụng seed cố định trong các thí nghiệm tương ứng để tái lập. Oracle gồm nghiệm tính tay, công thức đóng, tính chất toán học và NumPy/SciPy. Sai số tuyệt đối lớn nhất được dùng ở nhiều bài đối chiếu; một số bài tối ưu còn kiểm tra dư ràng buộc, dual gap hoặc gradient. Một test PASS chỉ xác nhận ca kiểm thử đã định nghĩa, không chứng minh đúng cho mọi đầu vào.

## 2. Kiến trúc và môi trường

```mermaid
flowchart LR
 U[Người dùng] --> H[HTML / JavaScript]
 H --> A[HTTP API Python]
 A --> M[mlmath: 6 chương]
 M --> K[Oracle và kiểm chứng]
 K --> H
 M --> E[Thực nghiệm]
 E --> O[JSON / PNG / HTML]
 T[pytest] --> M
```

| Thành phần | Vai trò |
|---|---|
| `mlmath/ch1.py` … `ch6.py`, `advanced.py` | Thuật toán và các hàm bổ sung |
| `chapters/` | Lý thuyết, đặc tả, bài tập, phân tích, câu hỏi, prompt |
| `flow/` | Quy trình, rules, mẫu prompt, checklist, pilot |
| `experiments/` | Sinh kết quả và báo cáo minh chứng |
| `outputs/` | Dữ liệu kết quả, PNG, HTML và log |
| `web/` | Trang chủ, giao diện demo, API cục bộ |
| `integration/` | Demo pipeline ML |
| `tests/` | Kiểm thử chung, kiểm thử hồi quy và đối chiếu |

NumPy xử lý mảng; SciPy/SymPy hỗ trợ đối chiếu; CVXOPT giải QP theo đề; Matplotlib vẽ đồ thị; pytest chạy kiểm thử. Phép nhân ma trận Chương 1 tự duyệt hàng/cột, không sử dụng `@` hay `np.dot` trong hàm cần tự cài. Các phép toán khác dùng NumPy theo phạm vi cho phép. Mã chính tập trung trong `mlmath/`, không sao chép sang từng thư mục chương.

## 3. Phần A — Quy trình Vibe Coding

### 3.1. A1 — Flow và cổng chất lượng

```mermaid
flowchart TD
 A[Đặc tả] --> B[Oracle độc lập] --> C[Prompt] --> D[Sinh hàm nhỏ] --> E[Đọc hiểu] --> F{Kiểm chứng}
 F -->|Sai| G[Gỡ lỗi và ghi log] --> C
 F -->|Đúng| H[Hoàn thiện tài liệu] --> I[Phản tư]
```

| Bước | Công việc | Minh chứng / cổng chất lượng |
|---|---|---|
| 1 | Đặc tả bài toán | Công thức, shape, miền hợp lệ, trường hợp biên |
| 2 | Xác lập oracle | Đáp án độc lập trước khi kiểm tra mã |
| 3 | Thiết kế prompt | Vai trò, ngữ cảnh, ràng buộc thư viện |
| 4 | Sinh mã từng hàm | Mã nguồn nhỏ, dễ rà soát |
| 5 | Đọc và hiểu | Giải thích công thức, vòng lặp, đầu ra |
| 6 | Kiểm chứng | Test độc lập, sai số, test biên |
| 7 | Gỡ lỗi | Tái hiện lỗi, sửa nguyên nhân, chạy lại test |
| 8 | Hoàn thiện | README, docstring, cấu trúc và commit |
| 9 | Phản tư | Nhận diện hạn chế và bài học |

Oracle và kiểm thử là hai cổng chất lượng quan trọng: nếu chưa biết đáp án độc lập, không thể khẳng định AI viết đúng; nếu test thất bại thì phải quay lại sửa. Việc hiểu mã cũng là điều kiện hoàn thành, không thể thay bằng số lượng test.

### 3.2. A2 — Quy tắc AI

- Khai báo ChatGPT GPT-6.2; sinh từng hàm có công thức, kiểu dữ liệu, kích thước, điều kiện biên và giải thích.
- NumPy cho thao tác số; không dùng @/dot trong phép nhân ma trận chương 1; không gọi inv/det/rank thay thuật toán tự cài. SciPy/sklearn/SymPy làm oracle, ngoại lệ LP/QP theo đề.
- Mỗi hàm cần test độc lập, test biên, tolerance phù hợp; không sửa test để che lỗi.
- Ghi prompt và kết quả thực tế, không bịa lịch sử. Sinh viên đọc, giải thích và commit từng phần.

### 3.3. A3 — Bốn mẫu prompt

1. Sinh hàm: Với công thức [F], input [shape], output [shape], chỉ dùng [thư viện], viết thuật toán từng bước, type hint/docstring và 5 test gồm 2 biên; oracle [O].
2. Giải thích: Giải thích từng khối của [code], liên hệ [F], chỉ rõ kích thước và sai số, cho ví dụ tính tay.
3. Gỡ lỗi: Với input [X], lỗi [trace], kỳ vọng [Y], tìm nguyên nhân, sửa tối thiểu và thêm regression test độc lập.
4. Tái cấu trúc: Giữ API và kết quả của [code], phân tích độ phức tạp, cải thiện tên/docstring, chạy lại test và so sánh trước/sau.

Các mẫu trên là hướng dẫn sử dụng, không phải nhật ký prompt đã thực hiện.

### 3.4. A4 — Definition of Done

- [ ] Spec, oracle đã xác lập trước khi sinh hàm
- [ ] Công thức, input/output, trường hợp biên rõ ràng
- [ ] Type hint và docstring
- [ ] Test độc lập, test biên, sai số hợp lý, tất cả pass
- [ ] Demo thay dữ liệu hoạt động, log kết quả thật
- [ ] Prompt log, lỗi và sửa lỗi thực tế
- [ ] Sinh viên tự giải thích được, commit nhỏ

Checklist là tiêu chuẩn kiểm tra, không đánh dấu toàn bộ đã đạt. Một số hàm còn thiếu docstring/type hint và đặc tả được bổ sung hồi cứu.

### 3.5. A5 — Môi trường tái lập

Dùng `requirements.txt`, môi trường `.venv` và `python -m pytest -v`. Không đưa môi trường ảo lên Git. Xem [README](README.md) và mục 7 để thực hiện.

### 3.6. A6 — Rủi ro và kiểm soát

| Rủi ro | Kiểm soát |
|---|---|
| Sai công thức | Tính tay và SymPy |
| Nhầm shape | Test ma trận chữ nhật |
| Pivot 0 / gần suy biến | Pivot từng cột, test biên và số điều kiện |
| Sai số đạo hàm | Sweep delta, so sánh giải tích |
| API sai | Chạy test thực tế, đọc traceback |
| Test vòng tròn | Oracle thư viện hoặc nghiệm đóng |
| Leakage | Fit chuẩn hóa/PCA chỉ trên train |
| Nhầm phương sai và độ lệch chuẩn | Kiểm tra đơn vị, bình phương sigma khi đối chiếu |

### 3.7. A7 — Pilot phép nhân ma trận

$$
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},\quad B=\begin{bmatrix}2&0\\1&2\end{bmatrix}
$$

Theo công thức $c_{ij}=\sum_k a_{ik}b_{kj}$:

| Ô | Tính tay | Python |
|---|---|---:|
| C11 | 1×2 + 2×1 | 4 |
| C12 | 1×0 + 2×2 | 4 |
| C21 | 3×2 + 4×1 | 10 |
| C22 | 3×0 + 4×2 | 8 |

$$AB=\begin{bmatrix}4&4\\10&8\end{bmatrix}$$

Kết quả lưu ở [pilot.json](outputs/pilot.json) khớp oracle tính tay, sai số tuyệt đối bằng 0; trường hợp sai kích thước được từ chối. HTML Pilot cho phép thay dữ liệu và so với NumPy. Chạy `python -m flow.pilot.pilot` để tái lập. **Giới hạn lịch sử:** Pilot được thực thi sau mã nền, không đáp ứng yêu cầu thứ tự trước phần B; không tạo lịch sử giả để che việc này. Xem [hồ sơ Pilot](flow/pilot/README.md).

## 4. Phần B — Sáu chương

Mỗi chương dưới đây có cơ sở toán học, luồng mã, bài cơ bản và bài ứng dụng, oracle, phân tích kết quả, giới hạn. Các số liệu được trích từ `outputs/evidence/results.json` đi kèm gói cập nhật; thời gian benchmark có thể khác khi chạy lại. Các tài liệu chuyên sâu và câu hỏi vấn đáp liên kết trực tiếp đến thư mục chương.


---

### 4.1. Chương 1 — Ma trận và định thức

**Tài liệu:** [Đặc tả](chapters/ch1_linear_algebra/spec.md) · [Lý thuyết](chapters/ch1_linear_algebra/theory.md) · [Bài tập](chapters/ch1_linear_algebra/exercises.md) · [Phân tích](chapters/ch1_linear_algebra/analysis.md) · [Vấn đáp](chapters/ch1_linear_algebra/questions.md) · [Prompt](chapters/ch1_linear_algebra/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch1.py`](mlmath/ch1.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Phép toán và kích thước ma trận

**Mục đích:** Biểu diễn nhiều quan sát và đặc trưng bằng một bảng số.

**Cơ sở toán học:** $A\in\mathbb R^{m\times k}, B\in\mathbb R^{k\times n}$; $C_{ij}=\sum_{l=1}^{k}A_{il}B_{lj}$. Chuyển vị: $(A^T)_{ij}=A_{ji}$. Chuyển vị liên hợp: $(A^H)_{ij}=\overline{A_{ji}}$.

**Luồng thực thi:** `matrix` chuẩn hóa ndarray; `square` kiểm tra vuông; `add` kiểm tra shape; `multiply` duyệt hàng i, cột j và tính tổng theo k, không gọi @ hoặc dot; `transpose` dựng lại từng phần tử; `power` nhân lặp từ I.

**Ví dụ tính tay:** A=[[1,2],[3,4]], B=[[2,0],[1,2]] cho AB=[[4,4],[10,8]]. Ví dụ C21=3·2+4·1=10. A²=[[7,10],[15,22]].

**Kiểm chứng và giới hạn:** So với NumPy; thử shape sai. Nhân tốn O(mkn); power đang nhân lặp |k| lần. k âm cần nghịch đảo; int(k) hiện có thể cắt số lẻ.



#### 2. Nhận dạng ma trận

**Mục đích:** Xác định cấu trúc để chọn phép tính thích hợp.

**Cơ sở toán học:** Tam giác trên: aij=0 khi i>j; dưới: aij=0 khi i<j. Đường chéo: cả hai. Đối xứng A=Aᵀ; Hermitian A=Aᴴ. Bậc thang: pivot dịch phải và hàng không ở dưới.

**Luồng thực thi:** `kinds` tìm vị trí khác 0 đầu tiên của từng hàng và so với cấu trúc tam giác, chuyển vị.

**Ví dụ tính tay:** [[2,1],[0,3]] là tam giác trên, bậc thang nhưng không đối xứng. [[2,i],[-i,3]] là Hermitian, không đối xứng theo chuyển vị thường.

**Kiểm chứng và giới hạn:** Tính tay từng tính chất; dung sai số thực có thể làm phân loại phụ thuộc thang đo.



#### 3. Định thức Laplace và khử Gauss

**Mục đích:** Kiểm tra khả nghịch, tính hệ số thể tích và so sánh độ phức tạp.

**Cơ sở toán học:** $\det A=\sum_j(-1)^{1+j}a_{1j}\det M_{1j}$. Đổi hàng đổi dấu; cộng bội hàng giữ nguyên định thức; ma trận tam giác có det bằng tích đường chéo.

**Luồng thực thi:** `det_laplace` xóa hàng và cột để gọi đệ quy tới cấp 1; `det_elim` chọn pivot lớn nhất theo trị tuyệt đối, đổi hàng, nhân pivot vào d, khử dưới pivot.

**Ví dụ tính tay:** A=[[1,2],[3,4]]: Laplace 4−6=−2. Khử R2←R2−3R1 cho đường chéo 1,−2, tích −2. Nếu đổi hai hàng trước thì phải đổi dấu.

**Kiểm chứng và giới hạn:** Oracle np.linalg.det; Laplace tăng trưởng giai thừa, khử O(n³). Không lấy thời gian một lần chạy làm kết luận tuyệt đối.



#### 4. Hạng và Gauss–Jordan

**Mục đích:** Tìm số hướng độc lập và giải hệ tuyến tính.

**Cơ sở toán học:** rank(A) là số pivot. Với A vuông hạng n, biến đổi [A|I] thành [I|A⁻¹].

**Luồng thực thi:** `rref` duyệt từng cột, chọn pivot, chuẩn hóa hàng, khử cả trên và dưới pivot. `rank` đếm cột pivot; `inverse` kiểm tra n pivot ở khối trái trước khi lấy khối phải.

**Ví dụ tính tay:** A=[[1,2],[3,4]]: R2←R2−3R1; R2←R2/(−2); R1←R1−2R2. Kết quả [I|[[-2,1],[1.5,−0.5]]].

**Kiểm chứng và giới hạn:** Kiểm tra AA⁻¹≈I và np.linalg.inv; [[1,2],[2,4]] phải báo suy biến. Ngưỡng tuyệt đối 1e−10 có thể sai với ma trận rất nhỏ.



#### 5. Nghịch đảo bằng phụ hợp và ứng dụng OLS

**Mục đích:** Đối chiếu hai cách tính nghịch đảo; liên hệ hồi quy tuyến tính.

**Cơ sở toán học:** $A^{-1}=\operatorname{adj}(A)/\det A$ khi det khác 0; $X^TXw=X^Ty$.

**Luồng thực thi:** `inverse_adj` tính phần bù đại số đã chuyển vị rồi chia det; OLS ở Ch6 dùng `inverse`.

**Ví dụ tính tay:** A=[[1,2],[3,4]] có adj=[[4,−2],[−3,1]], chia −2 cho cùng nghịch đảo Gauss–Jordan. Với y=1+2x, nghiệm w=[1,2].

**Kiểm chứng và giới hạn:** Dùng lstsq đối chiếu nghiệm; phương trình chuẩn làm bình phương số điều kiện của X, không phù hợp mọi dữ liệu.




#### Hai bài tự đặt và lời giải


#### Bài 1 — triển khai từng bước
A tam giác trên, các hàng lần lượt có pivot 2, 3, 4, 5. Không cần đổi hàng. Khi nhân các pivot thu 120; bốn cột pivot chứng minh rank 4. Nếu thay phần tử A44 bằng 0, kết quả dự kiến det=0 và rank=3. Đây là ca thử biến thể, chưa được ghi thành kết quả chạy riêng.

#### Bài 2 — từ dữ liệu đến mô hình
| x | y | hàng của X | y dự đoán theo nghiệm tay |
|---:|---:|---|---:|
|1|3|[1,1]|3|
|2|5|[1,2]|5|
|3|7|[1,3]|7|
|4|9|[1,4]|9|

Hệ phương trình: 4w0+10w1=24; 10w0+30w1=70. Lấy phương trình thứ hai trừ 2.5 lần phương trình đầu: 5w1=10. Suy ra w1=2, w0=1. Đầu ra là vector dài 2, không phải bốn nhãn y. Đối chiếu nghiệm đóng và sai số SSE. `experiments.evidence` dùng inverse tự cài, không gọi hồi quy sklearn.

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 0 | PASS |
| `ml` | 7.10543e-15 | PASS |
| `near_singular` | 6.95844e-17 | PASS |

![ch1_benchmark](outputs/evidence/ch1_benchmark.png)



#### Đọc biểu đồ benchmark
Trục ngang là cấp ma trận n=2…7; trục dọc logarit của thời gian giây. Ở n=7, bản JSON đi kèm có Laplace khoảng 0.04969 s và khử hàng 0.0001024 s (khoảng 485 lần). Không kết luận tỷ lệ này cố định vì chỉ đo một lần mỗi cỡ và máy khác nhau. Điều đáng chú ý là xu hướng tăng nhanh của Laplace.

#### Ổn định số
Ma trận [[1,1],[1,1+10⁻⁸]] có condition number khoảng 4×10⁸. Dù dư AA⁻¹−I nhỏ, nghịch đảo có thể rất nhạy với nhiễu đầu vào. Phân biệt residual và forward error; demo không bảo đảm độ chính xác với mọi thang đo.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.



---

### 4.2. Chương 2 — Không gian vector và ánh xạ tuyến tính

**Tài liệu:** [Đặc tả](chapters/ch2_vector_spaces/spec.md) · [Lý thuyết](chapters/ch2_vector_spaces/theory.md) · [Bài tập](chapters/ch2_vector_spaces/exercises.md) · [Phân tích](chapters/ch2_vector_spaces/analysis.md) · [Vấn đáp](chapters/ch2_vector_spaces/questions.md) · [Prompt](chapters/ch2_vector_spaces/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch2.py`](mlmath/ch2.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Hệ sinh, cơ sở, số chiều

**Mục đích:** Tách các hướng độc lập khỏi hệ vector.

**Cơ sở toán học:** Hệ cột độc lập khi rank bằng số cột; cơ sở là hệ độc lập sinh cùng không gian. dim Im(A)=rank(A).

**Luồng thực thi:** `basis` dùng cột pivot từ RREF nhưng lấy cột của ma trận ban đầu; không lấy cột RREF làm cơ sở ảnh.

**Ví dụ tính tay:** v1=(1,0), v2=(0,1), v3=(1,1) có v3=v1+v2; cơ sở v1,v2 và số chiều 2.

**Kiểm chứng và giới hạn:** Đối chiếu rank, khả năng biểu diễn mọi cột; dung sai pivot ảnh hưởng kết luận.



#### 2. Chuẩn và tích vô hướng

**Mục đích:** Đo độ dài, khoảng cách, độ lớn sai số.

**Cơ sở toán học:** $\|x\|_p=(\sum_i|x_i|^p)^{1/p}$, $p\ge1$; $\|x\|_\infty=\max_i|x_i|$; $\|A\|_F^2=\sum_{ij}|a_{ij}|^2$.

**Luồng thực thi:** `norms` lấy trị tuyệt đối, tổng lũy thừa, căn hoặc max. Tích vô hướng thực xᵀy dùng trong chiếu.

**Ví dụ tính tay:** x=(3,4): L1=7, L2=5, L∞=4. Hình cầu đơn vị L1 là hình thoi, L2 hình tròn, L∞ hình vuông.

**Kiểm chứng và giới hạn:** So sánh np.linalg.norm; với ma trận, max ở đây là max phần tử, không phải chuẩn toán tử vô cực.



#### 3. Đổi cơ sở và ánh xạ tuyến tính

**Mục đích:** Giữ nguyên vector hình học nhưng đổi cách biểu diễn tọa độ.

**Cơ sở toán học:** $B[u]_B=S[u]_S$, $P=B^{-1}S$, $[u]_B=P[u]_S$; với toán tử vuông và cùng quy ước, $A_{new}=P^{-1}A_{old}P$.

**Luồng thực thi:** `change_basis(B,S,u)` tính P bằng inverse rồi nhân u. `kernel` dùng biến tự do trong RREF, `basis` tìm ảnh.

**Ví dụ tính tay:** B=I, S=[[1,1],[0,1]], [u]S=(2,3) thì [u]B=(5,3). Với A=[[1,2],[2,4]], Ker sinh bởi (−2,1), Im sinh bởi (1,2), tổng chiều=2.

**Kiểm chứng và giới hạn:** Kiểm tra BP=S, B(Pu)=Su, AK=0; ánh xạ từ công thức cần dựng ma trận cột từ f(ei), chưa có API tổng quát tự phân tích công thức.



#### 4. Gram–Schmidt

**Mục đích:** Tạo hệ trực chuẩn mà không đổi không gian sinh.

**Cơ sở toán học:** $u_j=v_j-\sum_{i<j}(q_i^Tv_j)q_i$, $q_j=u_j/\|u_j\|_2$.

**Luồng thực thi:** `gram_schmidt` trừ hình chiếu lần lượt trên vector đã chuẩn hóa (dạng modified); kiểm tra norm gần 0 trước khi chia.

**Ví dụ tính tay:** v1=(1,1), v2=(1,0): q1=(1,1)/√2; u2=(1/2,−1/2); q2=(1,−1)/√2.

**Kiểm chứng và giới hạn:** QᵀQ≈I và QQᵀB≈B; gần phụ thuộc tuyến tính có thể mất trực giao.



#### 5. Trị riêng, chéo hóa và lũy thừa

**Mục đích:** Tìm hướng được biến đổi chỉ bằng hệ số tỷ lệ.

**Cơ sở toán học:** $Av=\lambda v$, $\det(A-\lambda I)=0$; $N_\lambda=\ker(A-\lambda I)$; $A=QDQ^T$ với A đối xứng thực.

**Luồng thực thi:** `characteristic` dùng truy hồi Faddeev–LeVerrier; `eigen_symmetric` xoay Jacobi để triệt phần tử ngoài chéo; `advanced.eigenspaces` dùng nghiệm đa thức np.roots và RREF phức.

**Ví dụ tính tay:** A=[[3,−2],[−2,3]] có λ=1,5, hướng (1,1),(1,−1). A²=Q diag(1,25) Qᵀ.

**Kiểm chứng và giới hạn:** AV≈VΛ, QᵀQ≈I; tổng trị riêng bằng trace, tích bằng det. Nghiệm bội, ma trận không chéo hóa được và đa thức điều kiện xấu cần thận trọng.



#### 6. Sylvester, Cholesky và PCA

**Mục đích:** Kiểm tra xác định dương và giảm số chiều.

**Cơ sở toán học:** $x^HAx>0$ với x khác 0; Sylvester: các định thức con chính đầu dương. $A=LL^H$. PCA: $Z=X-\bar X$, $C=Z^TZ/(n-1)$, $T=ZQ_k$.

**Luồng thực thi:** `positive` kiểm tra Hermitian rồi det con; `cholesky` tính từng Lij từ các phần tử trước; `pca` tâm hóa, tìm trị riêng Jacobi và lấy k hướng lớn nhất.

**Ví dụ tính tay:** A=[[4,2],[2,3]] cho L=[[2,0],[1,√2]]. Dữ liệu (1,2),(2,4),(3,6),(4,8) nằm trên một đường nên PCA 1 chiều giữ toàn bộ phương sai.

**Kiểm chứng và giới hạn:** LLᴴ≈A; PCA đối chiếu np.linalg.eigh, dấu vector riêng tùy ý. Cholesky cần xác định dương, không phải mọi ma trận hiệp phương sai đều đủ hạng.




#### Hai bài tự đặt và lời giải


#### Bài 1 — trực chuẩn từng cột
v1=(1,1,0,1), v2=(1,0,1,0), v3=(0,1,1,0). q1=v1/√3. Trừ hình chiếu của v2 lên q1: u2=(2/3,−1/3,1,−1/3), norm=√(5/3). Với v3 tiếp tục trừ hình chiếu lên q1 và q2; chuẩn hóa phần dư. Kết quả có ba cột trực chuẩn trong R⁴, kiểm tra QᵀQ=I3 và QQᵀB=B. Không so khớp từng dấu của Q với QR thư viện.

#### Bài 2 — PCA từng bước
Mean=(2.5,5); dữ liệu tâm hóa gồm (−1.5,−3),(−0.5,−1),(0.5,1),(1.5,3). Chia tích ZᵀZ cho 3 ra covariance. Định thức bằng 0, trace=25/3, nên hai trị riêng 0 và 25/3. Chọn hướng v=(1,2)/√5. Tọa độ mới là [−1.5√5,−0.5√5,0.5√5,1.5√5] (có thể đổi toàn bộ dấu). Tỷ lệ phương sai giữ lại bằng 100% vì dữ liệu đồng tuyến; không suy rộng sang dữ liệu thật.

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 2.22045e-16 | PASS |
| `span` | 4.44089e-16 | PASS |
| `ml` | 1.77636e-15 | PASS |
| `kernel` | 0 | PASS |
| `diagonal_power` | 2.13163e-14 | PASS |

![ch2_unit_balls](outputs/evidence/ch2_unit_balls.png)



#### Đọc hình cầu đơn vị
Mỗi đường là tập các điểm có chuẩn bằng 1. L1 nhọn ở trục, L2 tròn, L4 nằm giữa L2 và L∞, L∞ vuông. Đồ thị hiện dùng NumPy để dựng đường chuẩn tham khảo, không tự chứng minh `norms` đúng. PCA có eigenvalues 8.3333 và 0; dữ liệu hoàn toàn đồng tuyến nên chỉ cần một chiều. Sai số kiểm tra span 4.44×10⁻¹⁶ và QᵀQ 2.22×10⁻¹⁶ thuộc mức làm tròn double. V4 bổ sung ma trận [[2,1],[0,3]] có hai trị riêng 2 và 3, cùng kiểm tra đổi cơ sở độc lập.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.



---

### 4.3. Chương 3 — Giải tích ma trận

**Tài liệu:** [Đặc tả](chapters/ch3_matrix_calculus/spec.md) · [Lý thuyết](chapters/ch3_matrix_calculus/theory.md) · [Bài tập](chapters/ch3_matrix_calculus/exercises.md) · [Phân tích](chapters/ch3_matrix_calculus/analysis.md) · [Vấn đáp](chapters/ch3_matrix_calculus/questions.md) · [Prompt](chapters/ch3_matrix_calculus/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch3.py`](mlmath/ch3.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Gradient số

**Mục đích:** Tính tốc độ thay đổi hàm vô hướng theo từng biến.

**Cơ sở toán học:** $g_i\approx[f(x+he_i)-f(x)]/h$ (O(h)); trung tâm $[f(x+he_i)-f(x-he_i)]/(2h)$ (O(h²)).

**Luồng thực thi:** `gradient` tạo perturbation cùng shape x, thay từng phần tử, gọi f và chia chênh lệch; không sửa x đầu vào.

**Ví dụ tính tay:** f=x² tại x=2, h=0.1: tiến=4.1, trung tâm=4, đạo hàm thật=4.

**Kiểm chứng và giới hạn:** Đối chiếu đạo hàm giải tích, nhiều h; h quá nhỏ gây triệt tiêu số học. Các bậc sai số giả định hàm đủ trơn.



#### 2. Jacobian và Hessian

**Mục đích:** Biểu diễn đạo hàm của hàm vector và độ cong hàm vô hướng.

**Cơ sở toán học:** $J_{ij}=\partial f_i/\partial x_j$ (m×n); $H_{ij}=\partial^2f/\partial x_i\partial x_j$ (n×n).

**Luồng thực thi:** `jacobian` ghép đạo hàm theo từng trục thành cột; `hessian` áp dụng Jacobian lên gradient số.

**Ví dụ tính tay:** f(x,y)=(x+y,xy) tại (2,3): J=[[1,1],[3,2]]. Hàm g=x²−2xy+2y² có H=[[2,−2],[−2,4]].

**Kiểm chứng và giới hạn:** So sánh ma trận giải tích; H đối xứng nếu đạo hàm bậc hai liên tục; hessian số có sai số tích lũy.



#### 3. Tám công thức đạo hàm

**Mục đích:** Tạo gradient giải tích để kiểm tra và dùng trong ML.

**Cơ sở toán học:** Xem bảng công thức bên dưới; quy ước gradient vector cột, gradient ma trận cùng shape X.

**Luồng thực thi:** `derivative_cases` tạo 8 bộ hàm, dữ liệu và oracle giải tích; `loss_grad`, `loss_hessian` dùng công thức SSE.

**Ví dụ tính tay:** Với f(x)=xᵀAx, gradient=(A+Aᵀ)x; chỉ rút thành 2Ax khi A đối xứng.

**Kiểm chứng và giới hạn:** `test_derivatives` so gradient số với giải tích; det dùng det(X)X⁻ᵀ tại X khả nghịch, không áp dụng công thức inverse khi suy biến.



#### 4. Quy tắc tích và quy tắc chuỗi

**Mục đích:** Truyền đạo hàm qua các phép hợp và tích.

**Cơ sở toán học:** $J_{g\circ f}=J_g(f(x))J_f(x)$; $\nabla(u^Tv)=J_u^Tv+J_v^Tu$.

**Luồng thực thi:** `advanced.chain_product` dựng Jacobian giải tích rồi đối chiếu Jacobian số; kiểm tra tích với u=x², v=exp(x).

**Ví dụ tính tay:** f=(y,z,x), g=(u+w,v−w) cho g∘f=(x+y,z−x), J=[[1,1,0],[−1,0,1]].

**Kiểm chứng và giới hạn:** Lưu ý thí nghiệm V3 dùng một biến thể g khác nên J trong JSON V3 không nhất thiết giống V4; đọc hàm đang chạy. Không đổi thứ tự tích Jacobian.



#### 5. Taylor và hàm mất mát

**Mục đích:** Xấp xỉ hàm quanh một điểm và xây dựng công cụ tối ưu.

**Cơ sở toán học:** $f(x+d)\approx f(x)+g^Td+\tfrac12d^THd$; $L(w)=\|Xw-y\|^2$, $g=2X^T(Xw-y)$, $H=2X^TX$.

**Luồng thực thi:** `taylor` dùng gradient và Hessian số; `loss` tính SSE, `loss_grad` và `loss_hessian` tính giải tích.

**Ví dụ tính tay:** f=x²+y² tại (1,1), d=(0.1,0.2): bậc 1=2.6, bậc 2=2.65, giá trị thật 2.65.

**Kiểm chứng và giới hạn:** So sai số khi d giảm; SSE Hessian bán xác định dương, xác định dương khi X đủ hạng cột.



## Bảng tám công thức được kiểm thử

| Hàm vô hướng | Gradient | Kích thước |
|---|---|---|
| $a^Tx$ | $a$ | n |
| $x^TAx$ | $(A+A^T)x$ | n |
| $\|Ax-b\|^2$ | $2A^T(Ax-b)$ | n |
| $\operatorname{tr}(AX)$ | $A^T$ | như X |
| $\operatorname{tr}(X^TAX)$ | $(A+A^T)X$ | như X |
| $a^TXb$ | $ab^T$ | như X |
| $\|X\|_F^2$ | $2X$ | như X |
| $\det X$ | $(\det X)X^{-T}$ khi khả nghịch | n×n |




#### Hai bài tự đặt và lời giải


#### Bài 1 — đạo hàm trước khi chạy
Đạo hàm theo x là eˣ; theo y là 3y². Lấy đạo hàm lần nữa: H11=eˣ, H22=6y, H12=H21=0. Tại (0.4,0.6), gradient≈(1.491825,1.08), H=diag(1.491825,3.6). Sai phân số chỉ để đối chiếu, không thay thế công thức.

#### Bài 2 — loss hồi quy
w=(0,0) cho dự đoán (0,0,0,0), phần dư (−3,−5,−7,−9), SSE=164. Tính Xᵀr=(−24,−70), nhân 2 ra gradient (−48,−140). Hessian=[[8,20],[20,60]]. Hai định thức con chính là 8 và 80, nên Hessian xác định dương; nghiệm tối ưu duy nhất là (1,2).

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 5.01836e-09 | PASS |
| `ml` | 0 | PASS |
| `chain` | 6.5512e-12 | PASS |
| `product` | 9.98449e-11 | PASS |

![ch3_delta](outputs/evidence/ch3_delta.png)


![ch3_taylor](outputs/evidence/ch3_taylor.png)



#### Đọc biểu đồ đạo hàm và Taylor
Tại h=0.1, sai số norm gradient tiến khoảng 0.2051, trung tâm 0.01030. Tại h=10⁻⁵, lần lượt khoảng 1.95×10⁻⁵ và 1.00×10⁻¹⁰. Khi h=10⁻¹⁰, cả hai khoảng 5.92×10⁻⁷ do làm tròn. Không chọn h càng nhỏ càng tốt. Biểu đồ Taylor kiểm tra sai số giữa giá trị xấp xỉ và f thật khi điểm tiến gần tâm.


V4 kiểm tra quy tắc chuỗi bằng tích hai Jacobian thật và gradient tích hai hàm vector. Kết quả V3 ở bảng trên dùng ví dụ khác; không trộn hai ma trận oracle.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.



---

### 4.4. Chương 4 — Tổ hợp và xác suất

**Tài liệu:** [Đặc tả](chapters/ch4_probability/spec.md) · [Lý thuyết](chapters/ch4_probability/theory.md) · [Bài tập](chapters/ch4_probability/exercises.md) · [Phân tích](chapters/ch4_probability/analysis.md) · [Vấn đáp](chapters/ch4_probability/questions.md) · [Prompt](chapters/ch4_probability/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch4.py`](mlmath/ch4.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Đếm và xác suất có điều kiện

**Mục đích:** Đếm số trường hợp và cập nhật xác suất khi có thông tin.

**Cơ sở toán học:** P(n,k)=n!/(n−k)!; C(n,k)=P(n,k)/k!; P(A|E)=P(A∩E)/P(E).

**Luồng thực thi:** `perm` nhân số nguyên liên tiếp, `comb` chia nguyên; `bayes` nhân prior và likelihood rồi chuẩn hóa.

**Ví dụ tính tay:** Chọn 2 trong 5 có 10 cách; sắp thứ tự 2 trong 5 có 20 cách. Với prior 0.4,0.6 và likelihood 0.1,0.2, posterior 0.25,0.75.

**Kiểm chứng và giới hạn:** So math.comb, tính tay và Monte Carlo; P(E)=0 phải lỗi, đầu vào xác suất hợp lệ cần người gọi bảo đảm.



#### 2. Phân phối và sinh mẫu

**Mục đích:** Mô hình hóa đại lượng rời rạc/liên tục.

**Cơ sở toán học:** PMF là xác suất tại điểm rời rạc; PDF là mật độ, xác suất liên tục là tích phân; $F(x)=P(X\le x)$.

**Luồng thực thi:** `pdf` thực hiện công thức của normal, uniform, exponential, binomial, poisson, hypergeometric; `cdf` tổng PMF hoặc công thức giải tích. `sample` dùng biến đổi ngược đều/mũ và RNG NumPy cho một số phân phối.

**Ví dụ tính tay:** B(3,0.5) có P(X=2)=3/8. U(0,2) có mật độ 0.5; P(X≤1)=0.5. Mũ λ=2 có F(1)=1−e⁻².

**Kiểm chứng và giới hạn:** So scipy.stats; kiểm tra tổng PMF≈1. Chưa kiểm tra đầy đủ tham số; không dùng sample cho siêu bội vì nhánh mặc định Poisson; V4 có thí nghiệm siêu bội riêng.



#### 3. Kỳ vọng, phương sai, mốt, trung vị

**Mục đích:** Tóm tắt vị trí và rủi ro của phân phối.

**Cơ sở toán học:** $\mu=\sum x_ip_i$, $\operatorname{Var}(X)=\sum (x_i-\mu)^2p_i$.

**Luồng thực thi:** `discrete` sắp x tăng dần, tính trọng số, chọn mode và phần tử đầu tiên có CDF≥0.5.

**Ví dụ tính tay:** Phương án A luôn bằng 2 có Var=0; B nhận 0 hoặc 4 với p=0.5 có E=2, Var=4.

**Kiểm chứng và giới hạn:** Tính tay; mốt có thể không duy nhất, code trả một giá trị.



#### 4. Markov, Chebyshev, LLN và CLT

**Mục đích:** Đánh giá cận xác suất và độ ổn định của trung bình mẫu.

**Cơ sở toán học:** $P(X\ge a)\le E(X)/a$ với X không âm; $P(|X-\mu|\ge k)\le\sigma^2/k^2$. LLN: trung bình hội tụ; CLT: $\bar X\approx N(\mu,\sigma^2/n)$ trong điều kiện thích hợp.

**Luồng thực thi:** `experiments.evidence` mô phỏng cận và CLT, V4 thêm minh chứng trung bình tích lũy.

**Ví dụ tính tay:** X có E=2, Var=1: P(X≥6)≤1/3; P(|X−2|≥2)≤1/4. Cận không nhất thiết sát xác suất thật.

**Kiểm chứng và giới hạn:** Đối chiếu tần suất mô phỏng với cận; tăng n làm giảm độ phân tán trung bình, không bảo đảm sai số giảm đơn điệu từng lần chạy.



#### 5. Vector ngẫu nhiên và chuẩn nhiều chiều

**Mục đích:** Mô tả sự phụ thuộc giữa các đặc trưng.

**Cơ sở toán học:** $p_X(i)=\sum_j p_{ij}$, $\operatorname{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$, $\rho=\operatorname{Cov}/(\sigma_X\sigma_Y)$.

**Luồng thực thi:** `joint` tính biên, moment, E(Y|X) và tỷ trọng s tối thiểu phương sai trong [0,1]. `mvnormal` dùng ZLᵀ+μ, LLᵀ=C từ Ch2.

**Ví dụ tính tay:** X=−1,0,1 đồng xác suất, Y=X²: cov=0 nhưng Y phụ thuộc X. Với C=[[1,.5],[.5,1]], hai đặc trưng tương quan dương.

**Kiểm chứng và giới hạn:** Tổng bảng phải 1; phương sai bằng 0 thì tương quan không xác định; covariance mẫu chỉ xấp xỉ lý thuyết.



#### 6. Categorical Naive Bayes

**Mục đích:** Phân loại mẫu mới từ xác suất có điều kiện.

**Cơ sở toán học:** $P(c|z)\propto P(c)\prod_j P(z_j|c)$; smoothing $(N_{cjv}+\alpha)/(N_c+\alpha K_j)$.

**Luồng thực thi:** `naive_bayes` đếm theo lớp và giá trị, cộng log likelihood, chuẩn hóa score và chọn argmax.

**Ví dụ tính tay:** Hai lớp mỗi lớp 2 mẫu; lớp 0 có hai giá trị 0, lớp 1 có hai giá trị 1. Với z=1, α=1, likelihood 1/4 và 3/4; dự đoán lớp 1.

**Kiểm chứng và giới hạn:** Đối chiếu tính tay; giả định độc lập có điều kiện, không suy ra từ độc lập biên. Cần thống nhất tập category cho giá trị chưa gặp.




#### Hai bài tự đặt và lời giải


#### Bài 1 — Bayes và mô phỏng
Giả sử A1,A2 là hai nguồn tạo dữ liệu; E là sự kiện quan sát. Trong 100 trường hợp kỳ vọng có 40 từ A1 và 60 từ A2; trong đó lần lượt 4 và 12 thuộc E. Tổng 16, nên P(A1|E)=4/16. Mô phỏng 100.000 lần: chọn nguồn theo prior, sinh U đều, đánh dấu E nếu U nhỏ hơn likelihood tương ứng. Chỉ đếm nguồn trong các mẫu thuộc E. Không chia số mẫu E của từng nguồn cho 100.000 khi tính posterior.

#### Bài 2 — Naive Bayes
N0=N1=2, K=2. Với z=1, P(z|0)=(0+1)/(2+2)=1/4 và P(z|1)=(2+1)/(2+2)=3/4. Nhân prior .5 cho score .125,.375. Chia tổng .5 thu posterior .25,.75. Hàm trả nhãn 1 và vector xác suất theo thứ tự lớp tăng dần. Không phải phép kiểm tra accuracy trên tập test.

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 5.55112e-17 | PASS |
| `monte_carlo` | 0.00376759 | PASS |
| `ml` | 1.11022e-16 | PASS |

![ch4_clt](outputs/evidence/ch4_clt.png)



#### Đọc histogram và Monte Carlo
Histogram gồm 10.000 trung bình mẫu của phân phối mũ λ=1, mỗi mẫu n=30. Đường chuẩn đối chiếu có mean 1, độ lệch chuẩn 1/√30. Đây là CLT cho trung bình mẫu, không nói dữ liệu mũ ban đầu trở thành chuẩn. Posterior mô phỏng khoảng (0.25377,0.74623), lệch tối đa 0.00377 so Bayes. Với mẫu mũ, tần suất X≥3 khoảng 0.04937, cận Markov 1/3; tần suất |X−1|≥2 cũng khoảng 0.04937, cận Chebyshev 1/4. Hai cận hợp lệ nhưng lỏng. V4 có thêm LLN và siêu bội; xem HTML nâng cao.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.

**Yêu cầu tự học riêng:** [selfstudy.md](chapters/ch4_probability/selfstudy.md) hiện cần sinh viên tự hoàn thiện 1–2 trang và 3–5 câu hỏi. Nội dung lý thuyết ở báo cáo này do AI hỗ trợ, không được xem là bài tự học cá nhân đã hoàn thành.


---

### 4.5. Chương 5 — Các bài toán tối ưu

**Tài liệu:** [Đặc tả](chapters/ch5_optimization/spec.md) · [Lý thuyết](chapters/ch5_optimization/theory.md) · [Bài tập](chapters/ch5_optimization/exercises.md) · [Phân tích](chapters/ch5_optimization/analysis.md) · [Vấn đáp](chapters/ch5_optimization/questions.md) · [Prompt](chapters/ch5_optimization/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch5.py`](mlmath/ch5.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Mô hình hóa tối ưu và tính lồi

**Mục đích:** Tìm phương án tốt nhất trong miền chấp nhận.

**Cơ sở toán học:** $\min f(x)$ với $g_i(x)\le0$, $h_j(x)=0$. Hàm lồi thỏa Jensen; hàm C² trên miền lồi mở có Hessian bán xác định dương nếu và chỉ nếu lồi.

**Luồng thực thi:** `convex` lấy 30 cặp điểm và Hessian số; `advanced.convex_examples` có 6 hàm kèm nhãn giải tích.

**Ví dụ tính tay:** x²+y² lồi chặt; x² theo (x,y) lồi nhưng không chặt; x²−y² không lồi. x⁴ lồi chặt dù Hessian bằng 0 tại x=0.

**Kiểm chứng và giới hạn:** Dùng Hessian giải tích để chứng minh từng hàm cụ thể. Lấy mẫu chỉ là kiểm tra thực nghiệm, không chứng minh toàn miền.



#### 2. Quy hoạch tuyến tính và biến dư

**Mục đích:** Tối ưu hàm tuyến tính dưới ràng buộc tuyến tính.

**Cơ sở toán học:** $\min c^Tx$, $Ax=b$, $x\ge0$. Bất đẳng thức aᵀx≤b đổi thành aᵀx+s=b, s≥0.

**Luồng thực thi:** `lp` gọi scipy.optimize.linprog (đề cho phép), lấy x, fun và phần dư Ax−b.

**Ví dụ tính tay:** Max 3x+2y, x+y≤4, 2x+y≤5: các đỉnh (0,0),(2.5,0),(1,3),(0,4); tối ưu 9 tại (1,3).

**Kiểm chứng và giới hạn:** Tính tay các đỉnh và kiểm tra phần dư; nghiệm solver không thay thế đặc tả mô hình.



#### 3. Gradient Descent, Momentum, Newton

**Mục đích:** Giảm loss bằng cập nhật tham số.

**Cơ sở toán học:** $w_{t+1}=w_t-\eta_t g_t$; momentum $v_t=\beta v_{t-1}+g_t$; Newton $d=H^{-1}g$, cập nhật $w-\eta d$.

**Luồng thực thi:** `optimize` lưu path/loss, kiểm tra norm gradient, chọn fixed/decay/backtracking; Armijo giảm eta; nếu truyền H thì dùng inverse Hessian. `ascent` tối thiểu hóa −f.

**Ví dụ tính tay:** f=x²+3y², x0=(2,3), g=(4,18). GD η=0.1 cho (1.6,1.2); Newton η=1 cho (0,0).

**Kiểm chứng và giới hạn:** Kiểm tra loss, gradient norm, nghiệm đóng; chạm steps không có nghĩa hội tụ. Newton tốn giải hệ, H suy biến hoặc không dương gây vấn đề.



#### 4. Lagrange và KKT

**Mục đích:** Giải tối ưu có ràng buộc đẳng thức.

**Cơ sở toán học:** $\mathcal L=\tfrac12x^TQx+c^Tx+\lambda^T(Ax-b)$; hệ KKT $\begin{bmatrix}Q&A^T\\A&0\end{bmatrix}[x;\lambda]=[-c;b]$.

**Luồng thực thi:** `lagrange` dựng ma trận khối, gọi inverse Ch1 và lấy n phần tử đầu.

**Ví dụ tính tay:** Min x²+y² với x+y=2: 2x+λ=0, 2y+λ=0 → x=y=1, λ=−2.

**Kiểm chứng và giới hạn:** Đối chiếu nghiệm giải tích/minimize, ràng buộc Ax=b. Hệ KKT cần khả nghịch; điều kiện dừng không đủ cho bài không lồi.



#### 5. Vận tải đóng và mở — ví dụ slide

**Mục đích:** Phân phối hàng với chi phí thấp nhất.

**Cơ sở toán học:** $\min\sum_{ij}c_{ij}x_{ij}$, $\sum_jx_{ij}=S_i$, $\sum_ix_{ij}=R_j$, $x_{ij}\ge0$.

**Luồng thực thi:** `transport` cân bằng cung/cầu bằng điểm giả chi phí 0, trải ma trận thành vector, lập A_eq, giải linprog, kiểm tra phần dư và dual gap.

**Ví dụ tính tay:** Cung (1000,800), cầu (800,600), C=[[50,80],[100,40]]. Thêm cầu giả 400; X=[[800,0,200],[0,600,200]], chi phí 64000 nghìn đồng.

**Kiểm chứng và giới hạn:** Thiếu hàng: thêm nguồn giả; dư hàng: thêm đích giả. Hàng giả là thiếu/dư, không phải hàng thực. Đối chiếu nghiệm tay và đối ngẫu; thử cả ba dạng.



#### 6. Quy hoạch toàn phương — thuyền và đảo

**Mục đích:** Tìm điểm gần nhất trong đa giác lồi.

**Cơ sở toán học:** $\min\tfrac12\|x-a\|_2^2$ với Gx≤h; $P=I,q=-a,c=a^Ta/2$.

**Luồng thực thi:** `qp` gọi CVXOPT; `nearest_polygon` kiểm tra miền bị chặn, dựng đỉnh, chiếu hình học lên cạnh để làm oracle. SciPy chỉ dự phòng khi thiếu CVXOPT.

**Ví dụ tính tay:** a=(3,2), D=[0,1]²: x*=(1,1), d=√5; giá trị mục tiêu 2.5. Đây là dữ liệu tự chọn minh họa slide, không phải số thầy cho.

**Kiểm chứng và giới hạn:** Kiểm tra Gx≤h, so oracle hình học; nếu a trong miền thì x*=a. Miền rỗng hoặc suy biến không nằm trong hợp đồng demo.



#### 7. Logistic Regression L2

**Mục đích:** Ứng dụng tối ưu để tìm trọng số phân loại.

**Cơ sở toán học:** $p=\sigma(Xw)$, $L=\frac1n\sum_i[\log(1+e^{z_i})-y_iz_i]+\frac\lambda2\|w\|^2$, $g=X^T(p-y)/n+\lambda w$.

**Luồng thực thi:** `logistic` trả f,g,H, dùng logaddexp để ổn định; `optimize` huấn luyện bằng gradient hoặc Newton.

**Ví dụ tính tay:** X có cột 1 và x=1,2,3,4; y=0,0,1,1, λ=.1. w=0 cho p=.5; g=[0,−.5].

**Kiểm chứng và giới hạn:** Đối chiếu minimize cùng objective; accuracy chỉ là metric dự đoán, không chứng minh tối ưu. L2 trong code phạt cả hệ số intercept.




#### Hai bài tự đặt và lời giải


#### Bài 1 — lập dạng chuẩn
Đặt biến dư s1,s2≥0. Min −3x−2y, với x+y+s1=4; 2x+y+s2=5. A=[[1,1,1,0],[2,1,0,1]], b=[4,5], c=[−3,−2,0,0]. Giao hai đường ràng buộc cho x=1,y=3, cả hai slack bằng 0. So giá trị tại bốn đỉnh để chứng minh tối ưu.

#### Bài 2 — Logistic từng bước
Tại w=0, logit đều 0, p=.5, loss=log(2)≈.693147. Phần dư p−y=(.5,.5,−.5,−.5). Gradient=[0,−.5]; Hessian=Xᵀdiag(.25)X/4+.1I. Newton giải hệ để tìm hướng, sau đó cập nhật và lặp. Đối chiếu nghiệm minimize cùng L2; không so với mô hình có quy ước penalty khác.

#### Ví dụ bổ sung 5A — vận tải của thầy
| Kho | A | B | Thu giả | Tổng cung |
|---|---:|---:|---:|---:|
|C|800|0|200|1000|
|D|0|600|200|800|
|Tổng|800|600|400|1800|

Chi phí 800×50+600×40=64000 nghìn đồng. Tối ưu vì mỗi điểm thực được cấp từ kho rẻ nhất và đủ cung. Với thiếu hàng, nguồn giả phản ánh phần chưa đáp ứng, không phải hàng thật. Bấm 5A để thay cung/cầu.

#### Ví dụ bổ sung 5B — thuyền đến đảo
D=[0,1]² được viết G=[[1,0],[0,1],[-1,0],[0,-1]], h=[1,1,0,0]. a=(3,2), nên mỗi tọa độ gần nhất trong [0,1] là 1. Khoảng cách √5≈2.23607. Mục tiêu QP là 2.5, khác khoảng cách. CVXOPT đối chiếu với phép chiếu hình học. Bấm 5B để thử vị trí trong miền (khoảng cách 0).

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 0 | PASS |
| `slide_transport` | 0 | PASS |
| `ml` | 4.31856e-09 | PASS |
| `lagrange` | 4.44089e-16 | PASS |

![ch5_contours](outputs/evidence/ch5_contours.png)



#### Đọc quỹ đạo hội tụ
Mỗi đường đồng mức biểu diễn cùng giá trị f=x²+3y². Các phương pháp xuất phát (4,−3), mục tiêu (0,0). GD cố định 82 bước, giảm dần 200 bước (chạm giới hạn), backtracking 82, momentum 52, Newton 1. Loss cuối tương ứng khoảng 2.05e−15, 2.76e−8, 2.05e−15, 7.82e−16 và 0. Không kết luận Newton luôn nhanh nhất về thời gian hoặc momentum luôn cải thiện. Vận tải kiểm tra dual gap và dư ràng buộc; QP kiểm tra khoảng cách và oracle hình học. Xem hai demo 5A/5B; bộ test Windows có test_qp PASS.

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.


**Mô hình vận tải:** $\min \sum_{ij}c_{ij}x_{ij}$, tổng hàng theo hàng bằng cung, theo cột bằng cầu, $x_{ij}\ge0$. Nếu cung lớn hơn cầu, thêm điểm thu giả; nếu cung nhỏ hơn cầu, thêm điểm phát giả; chi phí giả bằng 0 theo slide. Hàng giả biểu thị phần dư/thiếu, không phải vận chuyển thật. Với QP, đặt $P=I,q=-a,c=\frac12a^Ta$ và $Gx\le h$, tối thiểu hóa nửa bình phương khoảng cách. Đối chiếu bằng chiếu hình học.


---

### 4.6. Chương 6 — Đặc trưng mẫu và phương pháp ước lượng

**Tài liệu:** [Đặc tả](chapters/ch6_estimation/spec.md) · [Lý thuyết](chapters/ch6_estimation/theory.md) · [Bài tập](chapters/ch6_estimation/exercises.md) · [Phân tích](chapters/ch6_estimation/analysis.md) · [Vấn đáp](chapters/ch6_estimation/questions.md) · [Prompt](chapters/ch6_estimation/prompts.md).

#### Cơ sở toán và cách triển khai


Công thức và ví dụ tính tay là cơ sở đối chiếu độc lập.


**Mã thực thi:** [`mlmath/ch6.py`](mlmath/ch6.py) và các hàm bổ sung trong [`advanced.py`](mlmath/advanced.py).


#### 1. Đặc trưng mẫu và dữ liệu nhóm

**Mục đích:** Ước lượng vị trí và độ phân tán từ quan sát.

**Cơ sở toán học:** $\bar x=\sum x_i/n$, $S^2=\sum(x_i-\bar x)^2/n$, $s^2=\sum(x_i-\bar x)^2/(n-1)$.

**Luồng thực thi:** `stats` dùng counts làm trọng số nếu có; `covariance` tâm hóa X và chia n−ddof.

**Ví dụ tính tay:** [2,3,4,5,6,7,8] có mean=5, tổng lệch bình phương 28, S²=4, s²=28/6. Dữ liệu nhóm dùng trung điểm khoảng nên chỉ xấp xỉ.

**Kiểm chứng và giới hạn:** np.var(ddof=0/1), np.cov; n=1 không có phương sai hiệu chỉnh. Giả định mẫu iid có phương sai hữu hạn để nói không chệch.



#### 2. Khoảng tin cậy trung bình, tỷ lệ, phương sai

**Mục đích:** Định lượng bất định khi ước lượng tham số.

**Cơ sở toán học:** Mean biết σ: $\bar x\pm z_{1-\alpha/2}\sigma/\sqrt n$; chưa biết σ dùng t. Tỷ lệ Wald: $\hat p\pm z\sqrt{\hat p(1-\hat p)/n}$. Variance: $[(n-1)s^2/\chi^2_{1-\alpha/2},(n-1)s^2/\chi^2_{\alpha/2}]$.

**Luồng thực thi:** `ci` chọn phân vị theo kind, sigma và side. Một phía dùng α thay α/2 và cận vô hạn hoặc 0 theo miền.

**Ví dụ tính tay:** Với mẫu [2,...,8], mean 5, s=√(28/6), df=6; CI t 95% khoảng [3.002,6.998].

**Kiểm chứng và giới hạn:** Mean t và variance cần giả định chuẩn để chính xác ở mẫu nhỏ; Wald xấp xỉ và có thể ra ngoài [0,1].



#### 3. Độ phủ và tính chệch

**Mục đích:** Kiểm tra tính chất thống kê bằng thí nghiệm lặp.

**Cơ sở toán học:** $E(S^2)=(n-1)\sigma^2/n$; $E(s^2)=\sigma^2$. Coverage = số khoảng chứa tham số thật / số lần lặp.

**Luồng thực thi:** `coverage` sinh mẫu chuẩn lặp; `advanced.coverage_sides` vector hóa 10000 lần cho 4 loại CI và 3 phía.

**Ví dụ tính tay:** Mức 95% với 10000 lần có độ lệch chuẩn tần suất khoảng √(.95·.05/10000)=0.00218.

**Kiểm chứng và giới hạn:** So mức danh nghĩa và coverage thực; không ép kết quả đúng 95%. Vector hóa coverage không tự chứng minh hàm ci đúng mọi nhánh.



#### 4. OLS

**Mục đích:** Tìm đường hồi quy tối thiểu tổng sai số bình phương.

**Cơ sở toán học:** $\hat w=(X^TX)^{-1}X^Ty$ khi X đủ hạng cột; đạo hàm SSE bằng 0.

**Luồng thực thi:** `ols` dùng inverse Ch1; đa thức và nhiều biến biểu diễn bằng thêm cột đặc trưng. Ch3 có gradient và Hessian để kiểm chứng.

**Ví dụ tính tay:** x=1,2,3,4, y=3,5,7,9: w=(1,2), dự đoán khớp cả 4 quan sát.

**Kiểm chứng và giới hạn:** np.linalg.lstsq/polyfit; phương trình chuẩn không dùng khi thiếu hạng nếu không xử lý thêm. SSE=0 trên mẫu không nói lên khả năng tổng quát.



#### 5. MLE

**Mục đích:** Chọn tham số làm dữ liệu quan sát có likelihood lớn nhất.

**Cơ sở toán học:** Normal: $\hat\mu=\bar x,\hat\sigma^2=S^2$; đa chiều: mean và covariance mẫu số n; categorical: $\hat p_j=N_j/n$; mũ: $\hat\lambda=1/\bar x$.

**Luồng thực thi:** `mle` trả tham số theo kind; Poisson dùng mean ở nhánh cuối. V3 đối chiếu normal bằng tối ưu số; V4 kiểm tra đa chiều và categorical.

**Ví dụ tính tay:** [2,...,8] cho μ=5, variance=4. Categorical [0,0,1,2] cho [0.5,0.25,0.25].

**Kiểm chứng và giới hạn:** norm.fit trả sigma chứ không phải variance. Tối ưu đa chiều/categorical bằng số còn thiếu; hàm không validate đầy đủ tên phân phối.



#### 6. MAP Beta–Bernoulli và Gaussian classifier

**Mục đích:** Kết hợp tiên nghiệm, sau đó dùng ước lượng để phân lớp.

**Cơ sở toán học:** $p(\theta|D)\propto p(D|\theta)p(\theta)$; posterior Beta(m+α,n−m+β); mode nội miền $(m+α−1)/(n+α+β−2)$.

**Luồng thực thi:** `map_beta` xử lý nghiệm nội miền hoặc một số mode biên, báo lỗi khi không duy nhất/khó xác định. `gaussian_classifier` ước lượng mean,cov từng lớp, thêm 1e−6I, tính log Bayes.

**Ví dụ tính tay:** m=7,n=10, Beta(2,2): MLE=.7, MAP=8/12≈.6667. Với n=1000,m=700: MAP=701/1002≈.6996.

**Kiểm chứng và giới hạn:** MAP tiến gần MLE khi n tăng với prior cố định; không dùng công thức mode nội miền nếu tham số posterior≤1. Gaussian cần covariance khả nghịch; ridge chỉ là ổn định số học.




#### Hai bài tự đặt và lời giải


#### Bài 1 — từ mẫu thô đến CI
| xi | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| xi−5 |−3|−2|−1|0|1|2|3|
| (xi−5)² |9|4|1|0|1|4|9|

Tổng 28, chia 7 được 4; chia 6 được 4.6667. CI trung bình t với df=6: 5±2.4469√(4.6667/7)≈[3.002,6.998]. Độ phủ kiểm tra bằng 10.000 mẫu độc lập n=30, không phải lấy lại 10.000 lần từ 7 số này. Đếm khoảng chứa μ=0 của phân phối mô phỏng.

#### Bài 2 — OLS và đánh giá
Từ XᵀX=[[4,10],[10,30]], Xᵀy=[24,70], giải cho w=(1,2). Dự đoán ŷ=(3,5,7,9), phần dư 0. Mô hình hoàn hảo trên dữ liệu tổng hợp đúng đường thẳng; không được báo cáo là chính xác 100% ngoài thực tế. Đối chiếu `np.linalg.lstsq` hoặc nghiệm tay.

#### Kết quả thực nghiệm và kiểm chứng

| Phép kiểm chứng (khóa JSON) | Sai số lớn nhất | Trạng thái theo file lưu |
|---|---:|---|
| `basic` | 0 | PASS |
| `ml` | 7.10543e-15 | PASS |
| `mle_numeric` | 2.63763e-06 | PASS |

![ch6_map](outputs/evidence/ch6_map.png)



#### Đọc MAP và độ phủ
Trục ngang logarit là n=10,100,1000; prior Beta(2,2) cố định, tỷ lệ thành công .7. MAP lần lượt .66667,.69608,.69960 tiến về MLE .7. Với 10.000 mẫu lặp, độ phủ mean Z=95.07%, mean t=95.30%, variance=94.63%, Wald=93.14%. Wald có sai lệch đáng kể hơn và không được coi là chính xác ở mọi n. V4 bổ sung một phía; xem bảng trong advanced_evidence.html. Kết quả MLE normal đối chiếu tối ưu số lệch tối đa 2.64×10⁻⁶ (dung sai riêng 1e−4). Không nhầm sigma với sigma².

Các giá trị trên lấy từ bộ `outputs/evidence/results.json` lưu trong bản tạo V3/V4; không phải cam kết rằng lần chạy trên máy khác giống hệt. Xem log và file trên máy đang báo cáo.



## 5. Phần C — Tích hợp ML

### 5.1. Mục tiêu và luồng dữ liệu

Pipeline là phần tích hợp được khuyến khích trong đề, minh họa sự liên kết của các chương. Dữ liệu tổng hợp mặc định có 12 quan sát, 3 đặc trưng và hai nhãn. Chia 10 mẫu train, 2 mẫu test. Trung bình và độ lệch chuẩn chỉ tính từ train; sau đó tâm hóa và PCA trên train, chiếu train/test bằng cùng phép biến đổi. Thêm cột bias, huấn luyện logistic có L2 bằng gradient descent backtracking, dự đoán xác suất và nhãn bằng ngưỡng 0.5. Gaussian classifier dùng MLE và Bayes để minh họa cách phân loại thứ hai.

```mermaid
flowchart TD
 X[Dữ liệu tổng hợp] --> S[Chia train và test]
 S --> N[Chuẩn hóa fit trên train]
 N --> P[PCA fit trên train]
 P --> L[Logistic L2: loss và gradient]
 L --> G[Gradient Descent]
 G --> Y[Dự đoán tập test]
 P --> M[Gaussian MLE và Bayes]
 M --> Y
```

| Chương | Thành phần tái sử dụng |
|---|---|
| 1 | Ma trận, hệ phương trình, nghịch đảo |
| 2 | PCA, trị riêng, Cholesky cho xác suất đa chiều |
| 3 | Gradient, Hessian và kiểm tra đạo hàm |
| 4 | Quy tắc Bayes và xác suất |
| 5 | Tối ưu tham số logistic |
| 6 | Thống kê, MLE và Gaussian classifier |

### 5.2. Kết quả pipeline mặc định

| Chỉ số | Giá trị lưu trong `outputs/ch7.json` |
|---|---|
| Chỉ số test | [0, 11] |
| Trị riêng PCA | 3.113585, 0.164246, 0.055502 |
| Xác suất dự đoán | 0.067011, 0.944080 |
| Nhãn dự đoán / nhãn thật | [0, 1] / [0, 1] |
| Accuracy | 100% (2/2 mẫu) |
| Gaussian MLE | [0, 1] |
| Loss ban đầu / cuối | 0.693147 / 0.198322 |

Accuracy trên hai mẫu không đủ để đánh giá khả năng tổng quát hóa. Không tuyên bố mô hình đạt 100% trên dữ liệu thực tế. Mã và dữ liệu kết quả: [integration/demo.py](integration/demo.py), [web/app.py](web/app.py), [ch7.json](outputs/ch7.json).

## 6. Kiểm thử và minh chứng

### 6.1. Kết quả đã xác nhận

| Phiên bản | Kết quả trên Windows theo log | Ý nghĩa |
|---|---|---|
| V2 | 53 passed | Mã nền và hai ví dụ Chương 5 |
| V3 | 61 passed | Thêm Pilot, kiểm thử bài tự đặt và lỗi list input |
| V4 | 69 passed, 2.25 s | Thêm 8 kiểm thử nâng cao, gồm CI một phía, MLE, quy tắc tích/chuỗi |

V6 không thay đổi thuật toán chính; kết quả 69 test là log V4 đã xác nhận, không tự động coi là log V6. Kiểm thử V6 tại môi trường tạo gói trước đó đạt 68 passed, 1 skipped do thiếu CVXOPT. Chạy lại tại máy báo cáo để xác nhận bản mới nhất.

### 6.2. Tổ chức test và tiêu chí

| File | Nội dung |
|---|---|
| [test_math.py](tests/test_math.py) | Nghịch đảo, pivot, ma trận suy biến, trị riêng, Cholesky, đạo hàm, phân phối, tối ưu, OLS và demo |
| [test_ch5_examples.py](tests/test_ch5_examples.py) | Ba trường hợp vận tải, đa giác lồi, đầu vào sai |
| [test_v3_evidence.py](tests/test_v3_evidence.py) | Pilot, list input, 12 bài tự đặt |
| [test_v4_advanced.py](tests/test_v4_advanced.py) | Không gian riêng, đổi cơ sở, tích/chuỗi, siêu bội, ascent, MLE, CI và sáu hàm lồi |

Kiểm chứng không chỉ dựa vào shape. Ví dụ nghịch đảo so với NumPy và tích đơn vị; đạo hàm giải tích so sai phân; phân phối so SciPy; QP so phép chiếu hình học; LP kiểm tra ràng buộc và dual gap. Sai số nhỏ phải được diễn giải cùng dung sai và điều kiện số. Không phải mọi test đều là oracle độc lập, nên cần đọc nội dung từng test khi vấn đáp.

### 6.3. Hồ sơ minh chứng

- [Kết quả thực nghiệm JSON](outputs/evidence/results.json) — số liệu gốc.
- [Báo cáo HTML cơ sở](outputs/evidence_report.html) — hình ảnh, bảng và kết luận.
- [Báo cáo HTML nâng cao](outputs/advanced_evidence.html) — các thực nghiệm V4.
- [Log pytest V4](outputs/pytest_v4.txt) — do sinh viên tạo trên máy; kiểm tra file tồn tại trước khi nộp.

GitHub có thể hiển thị mã nguồn HTML thay vì chạy trang; tải hoặc chạy server cục bộ theo mục 7. Các ảnh PNG đã liên kết tương đối để đọc ngay trong Markdown.

## 7. Hướng dẫn chạy và trình diễn

Tại thư mục gốc project trên Windows, nếu môi trường đã cài thì chỉ cần kích hoạt `.venv`.

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -v
python -m experiments.report
python -m experiments.advanced_report
python -m web.app
```

Mở Chrome và gõ `http://127.0.0.1:8765/`. Giữ terminal server mở. Trang chủ dẫn đến `/pilot`, `/demo`, `/evidence`, `/advanced`, `/tests`. Bấm Tính toán sau khi chỉnh dữ liệu; không tự thay đổi các tham số khác nếu chưa hiểu điều kiện của bài toán. Nếu chỉ cần báo cáo tĩnh, dùng `Start-Process .\outputs\evidence_report.html` và `Start-Process .\outputs\advanced_evidence.html`.

| Thứ tự | Thao tác demo đề xuất | Kết quả cần giải thích |
|---|---|---|
| 1 | Trang chủ, Pilot | Tính từng ô ma trận, oracle, sai số |
| 2 | Chương 1 | Thay ma trận, định thức, hạng, nghịch đảo; thử suy biến |
| 3 | Chương 2 | PCA, trị riêng, trực chuẩn; biểu đồ hình cầu ở minh chứng |
| 4 | Chương 3 | Thay bước sai phân hoặc vector, giải thích gradient và sai số |
| 5 | Chương 4 | Bayes, phân phối, số mẫu; histogram và mô phỏng |
| 6 | Chương 5 | Thay learning rate/số bước; giải thích loss và hội tụ |
| 7 | 5A vận tải | Thay cung/cầu để thử đóng, dư hoặc thiếu hàng |
| 8 | 5B đa giác | Với G như ví dụ hình vuông, h=[1,1,0,0], a=[3,2], nghiệm gần (1,1), d≈2.236 |
| 9 | Chương 6 | Thay mẫu, mức tin cậy, prior; so MLE/MAP |
| 10 | Pipeline và test | Fit trên train, dự đoán test, giới hạn dữ liệu nhỏ, xem log |

Các nội dung nâng cao V4 hiện có minh chứng HTML tĩnh, không phải toàn bộ đều có điều khiển tương tác riêng. Trình tự này là kịch bản kiểm tra đề xuất, không phải bằng chứng đã thao tác từng trường hợp trên trình duyệt Windows.

## 8. Phản tư Vibe Coding

### 8.1. Công cụ và phạm vi sử dụng

ChatGPT GPT-6.2 hỗ trợ sinh mã, xây dựng giao diện, mở rộng tài liệu, phân tích lỗi và viết test. Sinh viên chạy project, cung cấp log và ảnh, thực hiện commit/push. Nhật ký [PROMPT_LOG.md](PROMPT_LOG.md) giữ các sự kiện có căn cứ. Chưa có bản ghi đầy đủ mọi lượt prompt, nên chưa xác định được tổng số prompt, tỷ lệ mã đúng lần đầu hoặc thống kê lỗi đầy đủ theo loại. Không lấy số test PASS làm tỷ lệ prompt thành công.

### 8.2. Năm sự cố thực tế đáng chú ý

| Sự cố | Nguyên nhân / dấu hiệu | Phát hiện và cách xử lý | Bài học |
|---|---|---|---|
| Ch4: `sample()` trùng tham số `n` | Kích thước mẫu và số phép thử nhị thức dùng cùng tên | Demo báo TypeError; đổi tham số kích thước thành `size` | Đặc tả API và tên tham số trước khi viết |
| Ch6: oracle MLE sai đơn vị | `norm.fit` trả sigma, không phải sigma² | Test đối chiếu (5,4) với (5,2); bình phương sigma của oracle | Oracle cũng cần kiểm tra bằng công thức |
| Ch1/2: list input | Xác định dtype từ list không đúng | Thí nghiệm phát hiện TypeError; chuyển sang ndarray và thêm test hồi quy | Kiểm tra nhiều kiểu đầu vào hợp lệ |
| Web: URL có query string | Route so sánh nguyên URL, không tách query | Log HTTP 404 với `utm_source`; tách path bằng `urlsplit` | Kiểm thử HTTP thực tế, không chỉ test hàm |
| Web: kết quả lẫn chương và ngắt kết nối | Yêu cầu chồng lấn / kết nối bị hủy; log WinError 10053 | Ảnh và log người dùng; chuyển sang bấm tính toán, xử lý tuần tự, bắt lỗi kết nối | Kiểm soát trạng thái giao diện, test khi đổi tab |

Ngoài ra, cổng 8000 từng bị Windows từ chối (WinError 10013); đổi sang 8765 giúp khởi động. Đây là sự cố môi trường, không đủ căn cứ để xếp là lỗi toán của AI. CVXOPT thiếu ở môi trường sinh gói nhưng đã được cài trên máy người dùng và `test_qp` PASS ở V4.

### 8.3. Cải tiến flow và ranh giới sử dụng AI

Prompt tốt cần nêu công thức, kích thước, giới hạn thư viện, oracle và ví dụ biên; yêu cầu sinh mã theo hàm thay vì tạo toàn dự án một lần. Các lỗi thực tế cho thấy phải kiểm tra cả oracle lẫn mã và giao diện. Quy trình thực hiện ban đầu chưa đúng thứ tự Pilot trước phần B; về sau bổ sung kiểm thử hồi quy, minh chứng số liệu, giải thích công thức và kiểm tra HTTP. Không nên viết lại lịch sử như thể quy trình đã được tuân thủ ngay từ đầu.

Sinh viên cần tự xác định mô hình toán, đọc công thức, kiểm tra đáp án, giải thích code và quyết định kết luận. AI có thể hỗ trợ mã khung, gợi ý test, phát hiện lỗi và diễn giải, nhưng không thay thế việc học và kiểm chứng. Bản phản tư này là tổng hợp sự kiện quan sát được, cần sinh viên bổ sung nhận xét bằng lời của mình và thống kê thật trước khi nộp.

## 9. Đối chiếu yêu cầu và kết luận


| Yêu cầu | Minh chứng hiện có | Điểm cần hoàn tất |
|---|---|---|
| A1–A6: flow, rules, 4 template, checklist, môi trường, ≥6 rủi ro | `flow/`, `requirements.txt` | Sinh viên đọc và giải thích cổng chất lượng |
| A7: pilot trước B | `flow/pilot/`, `outputs/pilot.json` | Pilot chạy sau mã nền; không thể tuyên bố tuân thủ thứ tự ban đầu |
| B1: phép toán, nhận dạng, det, rank, inverse | `mlmath/ch1.py`, benchmark, tests | Dung sai tuyệt đối, đầu vào chưa được validate toàn diện |
| B2: cơ sở, chuẩn, đổi cơ sở, Gram, Im/Ker, trị riêng, Cholesky | `ch2.py`, `advanced.py`, unit balls | Đổi cơ sở tùy chỉnh chưa đầy đủ trên HTML; ánh xạ từ công thức cần dựng ma trận thủ công; trị riêng tổng quát có giới hạn |
| B3: gradient, J/H, 8 công thức, tích/chuỗi, Taylor | `ch3.py`, `advanced.py`, delta và Taylor PNG | Đạo hàm det tại suy biến chưa bao phủ |
| B4: xác suất, phân phối, mô phỏng, vector, chuẩn đa chiều | `ch4.py`, V3/V4 | Tự học 1–2 trang + 3–5 câu hỏi do sinh viên tự viết; kiểm tra tham số; siêu bội chưa tương tác đầy đủ |
| B5: 6 hàm lồi, ≥2 LP, GD/Newton, Lagrange, QP | `ch5.py`, `advanced.py`, 5A/5B, contours | Kiểm tra hội tụ và GUI nâng cao; hai LP có ví dụ tối ưu 2 biến và vận tải, cần xác nhận mô hình 2 biến được thầy chấp nhận là bài thực tế |
| B6: mẫu, CI, OLS, MLE, MAP | `ch6.py`, `advanced.py`, MAP và coverage | Độ phủ vector hóa; MLE nhiều chiều/categorical chưa tối ưu số độc lập; kiểm chứng biên còn thiếu |
| Mỗi chương: 2 bài tự đặt, spec, test, phân tích | `chapters/`, `experiments/`, `tests/` | Mã/test dùng chung; spec được mở rộng sau khi có mã |
| Mỗi chương: ≥2 prompt, ≥1 chưa tốt | `PROMPT_LOG.md`, `prompts.md` | **Chưa đủ**; không biến yêu cầu chung thành prompt riêng hoặc bịa lỗi |
| C1: pipeline tùy chọn | `integration/demo.py`, web mục Pipeline | Dữ liệu tổng hợp nhỏ; không suy rộng |
| C2: phản tư 3–4 trang | Log hiện có | Có bản tổng hợp phản tư ở mục 8; thống kê đầy đủ và phản tư cá nhân còn thiếu |
| C3: vấn đáp có thể | `questions.md` | Sinh viên tự giải thích và sửa code được |
| Nộp: Git + PDF ≤30 trang + tỷ lệ tham gia | Git đã push V4/V5.1 theo ảnh người dùng | Markdown tổng hợp đã có; PDF theo đề, thông tin nhóm, tỷ lệ và đăng ký cần xác nhận |


### 9.1. Kết luận

Project hiện có thư viện toán sáu chương, 12 bài tập tự đặt, hai ví dụ Chương 5, Pilot, các báo cáo HTML và mã kiểm thử. Log Windows V4 xác nhận 69 test thành công. Các thí nghiệm cho thấy vai trò của công thức toán, oracle và kiểm thử độc lập trong việc phát triển hệ thống với AI. Các hạn chế cần chú ý gồm ổn định số học, kiểm tra biên, độ phủ kiểm thử, dữ liệu tổng hợp nhỏ và các yêu cầu quy trình chưa có bằng chứng đầy đủ.

### 9.2. Việc cần hoàn tất trước khi nộp

- Điền thông tin giảng viên, nhóm, MSSV và mức độ tham gia thật; đăng ký nhóm theo hướng dẫn của thầy.
- Hoàn thiện bài tự học Chương 4 bằng lời sinh viên và nhật ký prompt riêng từng chương theo thực tế; không tạo prompt giả hay bịa lỗi.
- Đọc lại và tự giải thích thuật toán, thử sửa đầu vào; chạy lại test và lưu minh chứng bản cuối.
- Xác nhận với giảng viên việc nộp Markdown. Đề gốc vẫn ghi báo cáo tổng hợp PDF tối đa 30 trang (không tính phụ lục) và phản tư 3–4 trang. Nếu chưa được chấp thuận thay đổi, cần xuất PDF đúng quy định.
- Rà soát giới hạn toán học ở bảng trên và [V4_REVIEW.md](docs/V4_REVIEW.md), không tuyên bố hoàn thành 100% chỉ dựa vào số test.

### 9.3. Tài liệu tham chiếu

1. Đề bài giảng viên: *Bài tập lớn: Lập trình Phương pháp toán cho Máy học bằng Python với Vibe Coding*, mục 1–9.
2. Slide học phần: bài toán vận tải, quy hoạch toàn phương và các chương 1–6.
3. [Tài liệu nội bộ và đặc tả sáu chương](chapters/).
4. [Nhật ký AI](PROMPT_LOG.md) và [kết quả thực nghiệm](outputs/evidence/results.json).
5. [README và hướng dẫn tái lập](README.md).
