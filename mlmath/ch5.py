import numpy as np
from scipy.optimize import linprog
from .ch2 import eigen_symmetric
from .ch3 import gradient,hessian
from .ch1 import inverse

def convex(f,dim=2,seed=42):
    r=np.random.default_rng(seed);pairs=[];mins=[]
    for _ in range(30):
        x,y=r.normal(size=(2,dim));t=r.random();pairs.append(t*f(x)+(1-t)*f(y)-f(t*x+(1-t)*y));mins.append(min(eigen_symmetric(hessian(f,x))[0]))
    return dict(jensen=min(pairs)>=-1e-7,hessian=min(mins)>=-1e-5,min_eigen=min(mins))
def optimize(f,g,x,lr=.1,steps=200,mode='fixed',momentum=0,H=None,tol=1e-7):
    if mode not in ("fixed","decay","backtracking"): raise ValueError("Unknown step mode")
    x=np.asarray(x,float).copy();v=np.zeros_like(x);hist=[x.copy()];loss=[f(x)]
    for i in range(steps):
        grad=g(x)
        if np.sqrt(grad@grad)<tol:break
        direction=inverse(H(x))@grad if H else momentum*v+grad;v=direction
        a=lr/(1+i*.05) if mode=='decay' else lr
        if mode=='backtracking':
            if grad@direction<=0:direction=grad;v=grad
            for _ in range(60):
                if f(x-a*direction)<=f(x)-1e-4*a*(grad@direction):break
                a*=.5
        x=x-a*direction;hist.append(x.copy());loss.append(f(x))
        if not np.isfinite(loss[-1]):break
    return x,np.array(hist),np.array(loss)
def lp(c,A,b):
    r=linprog(c,A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    if not r.success:raise ValueError(r.message)
    return r.x,r.fun,np.asarray(A)@r.x-b

def lagrange(Q,c,A,b):
    Q,c,A,b=map(np.asarray,(Q,c,A,b));n=len(c);K=np.block([[Q,A.T],[A,np.zeros((len(b),len(b)))]])
    return (inverse(K)@np.r_[-c,b])[:n]
def qp(point,G,h):
    from cvxopt import matrix,solvers
    solvers.options['show_progress']=False;point=np.asarray(point,float);r=solvers.qp(matrix(np.eye(len(point))),matrix(-point),matrix(np.asarray(G,float)),matrix(np.asarray(h,float)))
    if r['status']!='optimal':raise ValueError(r['status'])
    return np.asarray(r['x']).ravel()
def logistic(X,y,l2=.1):
    X,y=np.asarray(X,float),np.asarray(y,float)
    def f(w):z=X@w;return np.mean(np.logaddexp(0,z)-y*z)+l2/2*(w@w)
    def p(w):return np.exp(-np.logaddexp(0,-X@w))
    def g(w):return X.T@(p(w)-y)/len(y)+l2*w
    def H(w):s=p(w);return X.T@(X*(s*(1-s))[:,None])/len(y)+l2*np.eye(X.shape[1])
    return f,g,H

def transport(cost, supply, demand):
    """Balance an arbitrary transport LP with a zero-cost dummy row/column."""
    C,S,R=map(lambda v:np.asarray(v,dtype=float),(cost,supply,demand))
    if S.ndim!=1 or R.ndim!=1 or not 1<=S.size<=20 or not 1<=R.size<=20 or C.shape!=(S.size,R.size):
        raise ValueError('Ma trận chi phí phải có kích thước số kho × số điểm nhận (1–20).')
    if any(not np.all(np.isfinite(v)) or np.any(v<0) for v in (C,S,R)):
        raise ValueError('Chi phí, nguồn cung, nhu cầu phải hữu hạn và không âm.')
    diff=S.sum()-R.sum();kind='Đóng';dummy=None
    if diff>0:
        R=np.r_[R,diff];C=np.c_[C,np.zeros(len(S))];kind='Mở – dư hàng';dummy='Điểm thu giả'
    elif diff<0:
        S=np.r_[S,-diff];C=np.vstack([C,np.zeros(len(R))]);kind='Mở – thiếu hàng';dummy='Điểm phát giả'
    m,n=C.shape; A=np.vstack([np.kron(np.eye(m),np.ones((1,n))),np.tile(np.eye(n),(1,m))]);b=np.r_[S,R]
    result=linprog(C.ravel(),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    if not result.success:raise ValueError(result.message)
    X=result.x.reshape(m,n); dual=result.eqlin.marginals; gap=float(result.fun-b@dual)
    residual=float(np.max(np.abs(A@result.x-b))); reduced=C.ravel()-A.T@dual
    return dict(kind=kind,dummy=dummy,balanced_cost=C,supply=S,demand=R,plan=X,route_cost=C*X,total_cost=float(result.fun),row_totals=X.sum(1),column_totals=X.sum(0),verification=dict(pass_=bool(residual<1e-7 and abs(gap)<1e-6 and min(reduced)>=-1e-7 and X.min()>=-1e-7),constraint_error=residual,dual_gap=gap,dual_objective=float(b@dual),min_reduced_cost=float(min(reduced))))

def nearest_polygon(point,G,h):
    """Nearest point in a bounded 2D convex polygon; edge projection is an independent oracle."""
    from itertools import combinations
    a,G,h=map(lambda v:np.asarray(v,float),(point,G,h))
    if a.shape!=(2,) or G.ndim!=2 or G.shape[1]!=2 or h.shape!=(len(G),) or not 3<=len(G)<=30 or not all(np.isfinite(v).all() for v in (a,G,h)) or np.any(np.linalg.norm(G,axis=1)==0):raise ValueError('Cần điểm 2D, G có 3–30 hàng khác 0 và h tương ứng, số hữu hạn.')
    for j in range(2):
        for sign in (-1,1):
            c=np.zeros(2);c[j]=sign
            r=linprog(c,A_ub=G,b_ub=h,bounds=[(None,None)]*2,method='highs')
            if not r.success:raise ValueError('Đa diện phải không rỗng và bị chặn.')
    vertices=[]
    for i,j in combinations(range(len(G)),2):
        M=G[[i,j]]
        if abs(np.linalg.det(M))<1e-12:continue
        v=np.linalg.solve(M,h[[i,j]])
        if np.all(G@v<=h+1e-8) and not any(np.linalg.norm(v-w)<1e-8 for w in vertices):vertices.append(v)
    if len(vertices)<3:raise ValueError('Đa giác phải có diện tích dương.')
    V=np.array(vertices);center=V.mean(0);V=V[np.argsort(np.arctan2(V[:,1]-center[1],V[:,0]-center[0]))]
    candidates=[]
    if np.all(G@a<=h+1e-10):candidates.append(a)
    for u,v in zip(V,np.roll(V,-1,axis=0)):
        d=v-u;t=np.clip((a-u)@d/(d@d),0,1);candidates.append(u+t*d)
    oracle=min(candidates,key=lambda x:np.linalg.norm(x-a))
    try:
        x=qp(a,G,h);solver='CVXOPT'
    except ImportError:
        from scipy.optimize import minimize
        r=minimize(lambda x:.5*np.sum((x-a)**2),center,jac=lambda x:x-a,constraints=[dict(type='ineq',fun=lambda x:h-G@x,jac=lambda x:-G)],method='SLSQP',options={'ftol':1e-12})
        if not r.success:raise ValueError(r.message)
        x=r.x;solver='SciPy SLSQP (dự phòng; chưa kiểm chứng CVXOPT)'
    residual=float(max(0,np.max(G@x-h)));error=float(np.linalg.norm(x-oracle))
    return dict(point=a,vertices=V,nearest=x,distance=float(np.linalg.norm(x-a)),objective=float(.5*np.sum((x-a)**2)),solver=solver,oracle=oracle,verification={'pass':bool(residual<1e-6 and error<1e-3),'constraint_violation':residual,'oracle_error':error},G=G,h=h)
