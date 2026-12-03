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
