import numpy as np
from .ch1 import rref,rank,inverse,det_elim

def basis(a):
    a=np.asarray(a,float); _,p=rref(a); return a[:,p]
def norms(x,p=2):
    if not np.isfinite(p) or p<1: raise ValueError("p must be finite and >= 1; use maximum for infinity")
    x=np.asarray(x); return dict(euclid=float(np.sqrt(np.sum(abs(x)**2))),maximum=float(np.max(abs(x))),lp=float(np.sum(abs(x)**p)**(1/p)),frobenius=float(np.sqrt(np.sum(abs(x)**2))))
def change_basis(B,S,u):
    P=inverse(B)@np.asarray(S); return P,P@np.asarray(u)
def gram_schmidt(a):
    a=np.asarray(a,float); q=[]
    for v in a.T:
        v=v.copy()
        for u in q:v-=np.dot(u,v)*u
        n=np.sqrt(v@v)
        if n<1e-10:raise ValueError('Dependent vectors')
        q.append(v/n)
    return np.array(q).T
def kernel(a):
    r,p=rref(a); free=[j for j in range(r.shape[1]) if j not in p]; out=np.zeros((r.shape[1],len(free)))
    for k,j in enumerate(free):
        out[j,k]=1
        for i,l in enumerate(p):out[l,k]=-r[i,j]
    return out
def characteristic(a):
    a=np.asarray(a,float); n=len(a); B=np.eye(n); coeff=[1.]
    for k in range(1,n+1):
        B=a@B; c=-np.trace(B)/k;coeff.append(c);B+=c*np.eye(n)
    return np.array(coeff)*(-1)**n # det(A-lambda I)
def eigen_symmetric(a,tol=1e-10):
    a=np.asarray(a,float).copy(); n=len(a); Q=np.eye(n)
    if not np.allclose(a,a.T):raise ValueError('Symmetric matrix required')
    for _ in range(max(1,100*n*n)):
        off=np.triu(abs(a),1); p,q=np.unravel_index(np.argmax(off),off.shape)
        if off[p,q]<tol:break
        theta=.5*np.arctan2(2*a[p,q],a[q,q]-a[p,p]); c,s=np.cos(theta),np.sin(theta); J=np.eye(n);J[p,p]=J[q,q]=c;J[p,q]=s;J[q,p]=-s
        a=J.T@a@J;Q=Q@J
    else:raise RuntimeError('Jacobi did not converge')
    idx=np.argsort(np.diag(a));return np.diag(a)[idx],Q[:,idx]
def positive(a):
    a=np.asarray(a);return np.allclose(a,a.conj().T) and all(det_elim(a[:i,:i]).real>0 for i in range(1,len(a)+1))
def cholesky(a):
    a=np.asarray(a); L=np.zeros_like(a,dtype=np.result_type(a,float))
    if not np.allclose(a,a.conj().T):raise ValueError('Hermitian required')
    for i in range(len(a)):
        for j in range(i+1):
            s=a[i,j]-sum(L[i,k]*L[j,k].conjugate() for k in range(j))
            if i==j:
                if s.real<=0:raise ValueError('Not positive definite')
                L[i,j]=np.sqrt(s.real)
            else:L[i,j]=s/L[j,j]
    return L
def pca(X,k=2):
    X=np.asarray(X,float); Z=X-X.mean(0); v,Q=eigen_symmetric(Z.T@Z/(len(Z)-1));return Z@Q[:,-k:][:,::-1],v[::-1],Q[:,::-1]
