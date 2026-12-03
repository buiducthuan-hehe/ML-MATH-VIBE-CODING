# Hai bài tự đặt – Giải tích ma trận

## Cơ bản
f(x,y)=exp(x)+y³ tại (0.4,0.6); Hessian=diag(exp(0.4),3.6).

## Ứng dụng ML
X=[[1,1],[1,2],[1,3],[1,4]], y=[3,5,7,9], w=[0,0]; gradient SSE=[-48,-140].

Chạy `python -m experiments.evidence` từ thư mục gốc. Kết quả thực tế: `outputs/evidence/results.json`, khóa `3`.


## Lời giải và oracle
### Bài cơ bản
Gradient=(exp(0.4),1.08), Hessian chéo (exp(0.4),3.6); đạo hàm chéo bằng 0.

### Bài ML
Tại w=0, phần dư −y; 2Xᵀ(−y)=(-48,-140); Hessian=2XᵀX.


## Lời giải chi tiết để báo cáo

### Bài 1 — đạo hàm trước khi chạy
Đạo hàm theo x là eˣ; theo y là 3y². Lấy đạo hàm lần nữa: H11=eˣ, H22=6y, H12=H21=0. Tại (0.4,0.6), gradient≈(1.491825,1.08), H=diag(1.491825,3.6). Sai phân số chỉ để đối chiếu, không thay thế công thức.

### Bài 2 — loss hồi quy
w=(0,0) cho dự đoán (0,0,0,0), phần dư (−3,−5,−7,−9), SSE=164. Tính Xᵀr=(−24,−70), nhân 2 ra gradient (−48,−140). Hessian=[[8,20],[20,60]]. Hai định thức con chính là 8 và 80, nên Hessian xác định dương; nghiệm tối ưu duy nhất là (1,2).
