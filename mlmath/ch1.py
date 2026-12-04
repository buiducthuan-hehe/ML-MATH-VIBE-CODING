import numpy as np

def matrix(a):
    a=np.asarray(a)
    if a.ndim!=2: raise ValueError("Expected matrix")
    return a

def transpose(a, conjugate=False):
    a=matrix(a); return np.array([[a[i,j].conjugate() if conjugate else a[i,j] for i in range(a.shape[0])] for j in range(a.shape[1])])

def add(a,b):
    a,b=matrix(a),matrix(b)
    if a.shape!=b.shape: raise ValueError('Shape mismatch')
    return a+b

def multiply(a,b):
    a,b=matrix(a),matrix(b)
    if a.shape[1]!=b.shape[0]: raise ValueError('Shape mismatch')
    return np.array([[sum(a[i,k]*b[k,j] for k in range(a.shape[1])) for j in range(b.shape[1])] for i in range(a.shape[0])])

def square(a):
    a=matrix(a)
    if a.shape[0]!=a.shape[1]: raise ValueError('Square matrix required')
    return a

def power(a,k):
    a=square(a); k=int(k); r=np.eye(len(a)); a=inverse(a) if k<0 else a
    for _ in range(abs(k)): r=multiply(r,a)
    return r

def rref(a,tol=1e-10):
    a=matrix(a).astype(np.result_type(np.asarray(a), float)).copy(); piv=[]; row=0
    for j in range(a.shape[1]):
        if row==len(a): break
        p=row+np.argmax(abs(a[row:,j]))
        if abs(a[p,j])<=tol: continue
        a[[row,p]]=a[[p,row]]; a[row]/=a[row,j]
        for i in range(len(a)):
            if i!=row: a[i]-=a[i,j]*a[row]
        piv.append(j); row+=1
    a[abs(a)<tol]=0
    return a,piv

def rank(a): return len(rref(a)[1])
def inverse(a):
    a=square(a); n=len(a); r,p=rref(np.hstack((a,np.eye(n))))
    if p[:n]!=list(range(n)): raise ValueError('Singular matrix')
    return r[:,n:]
def det_laplace(a):
    a=square(a); n=len(a)
    if n==0:return 1
    if n==1:return a[0,0]
    return sum((-1)**j*a[0,j]*det_laplace(np.delete(np.delete(a,0,0),j,1)) for j in range(n))
def det_elim(a):
    a=square(a).astype(np.result_type(np.asarray(a),float)).copy(); d=1
    for j in range(len(a)):
        p=j+np.argmax(abs(a[j:,j]))
        if a[p,j]==0:return 0.
        if p!=j:a[[j,p]]=a[[p,j]];d=-d
        d*=a[j,j]
        for i in range(j+1,len(a)):a[i,j:]-=a[i,j]/a[j,j]*a[j,j:]
    return d

def inverse_adj(a):
    a=square(a); d=det_laplace(a)
    if abs(d)<1e-10:raise ValueError('Singular matrix')
    return np.array([[(-1)**(i+j)*det_laplace(np.delete(np.delete(a,j,0),i,1))/d for j in range(len(a))] for i in range(len(a))])
def kinds(a):
    a=matrix(a); sq=a.shape[0]==a.shape[1]; leads=[next(iter(np.flatnonzero(abs(r)>1e-10)),a.shape[1]) for r in a]; nz=[i for i in leads if i<a.shape[1]]
    return dict(echelon=leads==sorted(leads) and len(nz)==len(set(nz)), upper=sq and np.allclose(a,np.triu(a)),lower=sq and np.allclose(a,np.tril(a)),diagonal=sq and np.allclose(a,np.diag(np.diag(a))),symmetric=sq and np.allclose(a,a.T),hermitian=sq and np.allclose(a,a.conj().T))
