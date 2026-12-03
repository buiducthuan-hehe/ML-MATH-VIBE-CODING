"""Additional mathematical experiments; independent reference libraries are used in tests only."""
import numpy as np
from . import ch1, ch2, ch3, ch5, ch6
from scipy.stats import norm, t, chi2


def eigenspaces(A, tol=1e-7):
    """Small real square matrices: characteristic polynomial roots and RREF null spaces.

    Polynomial root finding is numerical; repeated/ill-conditioned roots may be unreliable.
    Returns (eigenvalue, basis) pairs, with complex arithmetic where needed.
    """
    A=np.asarray(A,float)
    if A.ndim!=2 or A.shape[0]!=A.shape[1] or not 1<=len(A)<=8:
        raise ValueError('Expected square matrix of order 1–8')
    roots=np.roots(ch2.characteristic(A)); groups=[]
    for z in roots:
        if not any(abs(z-w)<=tol*max(1,abs(z)) for w in groups): groups.append(z)
    result=[]
    for z in groups:
        M=A.astype(complex)-z*np.eye(len(A)); R,p=ch1.rref(M,tol=tol*max(1,np.max(abs(M))))
        free=[j for j in range(len(A)) if j not in p]; V=np.zeros((len(A),len(free)),complex)
        for k,j in enumerate(free):
            V[j,k]=1
            for i,l in enumerate(p): V[l,k]=-R[i,j]
        if not free: raise ValueError('Numerically unresolved eigenspace')
        result.append((z,V))
    return result


def chain_product(x):
    """Jacobians for g(f(x)) and gradient of u(x)^T v(x)."""
    x=np.asarray(x,float)
    f=lambda z:np.array([z[1],z[2],z[0]])
    g=lambda z:np.array([z[0]+z[2],z[1]-z[2]])
    Jf=np.array([[0,1,0],[0,0,1],[1,0,0]])
    Jg=np.array([[1,0,1],[0,1,-1]])
    u=lambda z:z**2; v=lambda z:np.exp(z)
    product=np.diag(2*x).T@v(x)+np.diag(v(x)).T@u(x)
    return Jg@Jf,ch3.jacobian(lambda z:g(f(z)),x),product,ch3.gradient(lambda z:u(z)@v(z),x)


def ascent(f,g,x,lr=.1,steps=1000,tol=1e-8):
    """Maximize by minimizing the negative objective with backtracking."""
    w,path,loss=ch5.optimize(lambda z:-f(z),lambda z:-g(z),x,lr=lr,steps=steps,mode='backtracking',tol=tol)
    return w,path,-loss


def coverage_sides(n=30,reps=10000,seed=42,confidence=.95):
    """Normal mean (known/unknown sigma), variance and Bernoulli Wald coverage."""
    rng=np.random.default_rng(seed); X=rng.normal(size=(reps,n)); m=X.mean(1); s=X.std(1,ddof=1); ss=(n-1)*s*s
    p=rng.binomial(n,.4,size=reps)/n; se=np.sqrt(p*(1-p)/n); out={}
    for side in ('two','lower','upper'):
        alpha=(1-confidence)/(2 if side=='two' else 1); z=norm.ppf(1-alpha); q=t.ppf(1-alpha,n-1)
        bounds={'Mean Z':(m-z/np.sqrt(n),m+z/np.sqrt(n),0), 'Mean t':(m-q*s/np.sqrt(n),m+q*s/np.sqrt(n),0),'Variance':(ss/chi2.ppf(1-alpha,n-1),ss/chi2.ppf(alpha,n-1),1),'Proportion Wald':(p-z*se,p+z*se,.4)}
        out[side]={k:float(np.mean((lo<=truth if side!='upper' else np.ones(reps,bool))&(hi>=truth if side!='lower' else np.ones(reps,bool)))) for k,(lo,hi,truth) in bounds.items()}
    return out


def convex_examples():
    """Six explicit polynomial examples; Hessian certificates valid globally."""
    cases=[('x²+y²',lambda z:z@z,'Lồi chặt'),('x²+3y²',lambda z:z[0]**2+3*z[1]**2,'Lồi chặt'),('x²',lambda z:z[0]**2,'Lồi, không lồi chặt'),('x+y',lambda z:z.sum(),'Lồi, không lồi chặt'),('−x²−y²',lambda z:-z@z,'Không lồi'),('x²−y²',lambda z:z[0]**2-z[1]**2,'Không lồi')]
    return [(name,label,ch5.convex(f)) for name,f,label in cases]
