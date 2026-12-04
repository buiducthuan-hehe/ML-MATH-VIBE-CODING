import numpy as np

def gradient(f,x,h=1e-5,central=True):
    if not np.isfinite(h) or h<=0: raise ValueError("Step h must be positive and finite")
    x=np.asarray(x,float); g=np.zeros_like(x)
    for i in np.ndindex(x.shape):
        e=np.zeros_like(x);e[i]=h;g[i]=(f(x+e)-f(x-e if central else x))/(2*h if central else h)
    return g
def jacobian(f,x,h=1e-5):
    x=np.asarray(x,float);return np.stack([(np.asarray(f(x+e*h))-np.asarray(f(x-e*h)))/(2*h) for e in np.eye(x.size)],axis=-1)
def hessian(f,x,h=1e-4):return jacobian(lambda z:gradient(f,z,h),np.asarray(x),h)
def derivative_cases():
    A=np.array([[2.,1.],[3.,4.]]); a=np.array([1.,2.]);b=np.array([3.,-1.]);x=np.array([.8,1.2]);X=np.array([[2.,1.],[1.,3.]])
    from .ch1 import det_elim,inverse
    return [('aTx',lambda x:a@x,x,lambda x:a),('xTAx',lambda x:x@A@x,x,lambda x:(A+A.T)@x),('least_squares',lambda x:np.sum((A@x-b)**2),x,lambda x:2*A.T@(A@x-b)),('trace_AX',lambda X:np.trace(A@X),X,lambda X:A.T),('trace_XTAX',lambda X:np.trace(X.T@A@X),X,lambda X:(A+A.T)@X),('aTXb',lambda X:a@X@b,X,lambda X:np.outer(a,b)),('frobenius_squared',lambda X:np.sum(X**2),X,lambda X:2*X),('det',det_elim,X,lambda X:det_elim(X)*inverse(X).T)]
def taylor(f,x,z,order=2):
    x,z=np.asarray(x),np.asarray(z);d=z-x;v=f(x)+gradient(f,x)@d
    return v+(0.5*d@hessian(f,x)@d if order==2 else 0)
def loss(X,y,w):return np.sum((X@w-y)**2)
def loss_grad(X,y,w):return 2*X.T@(X@w-y)
def loss_hessian(X):return 2*X.T@X
