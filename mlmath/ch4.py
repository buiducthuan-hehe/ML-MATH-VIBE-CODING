import math
import numpy as np
from .ch2 import cholesky

def perm(n,k=None):
    k=n if k is None else k
    if not 0<=k<=n:return 0
    r=1
    for i in range(k):r*=n-i
    return r
def comb(n,k):return perm(n,k)//perm(k) if 0<=k<=n else 0
def bayes(prior,likelihood):
    p=np.asarray(prior,float)*np.asarray(likelihood,float);s=p.sum()
    if s<=0:raise ValueError('Zero evidence')
    return s,p/s
def pdf(name,x,**p):
    x=np.asarray(x,float);mu=p.get('mu',0);s=p.get('sigma',1);lam=p.get('lam',1);n=p.get('n',10);q=p.get('p',.5);a=p.get('a',0);b=p.get('b',1)
    if name=='normal':return np.exp(-.5*((x-mu)/s)**2)/(s*np.sqrt(2*np.pi))
    if name=='uniform':return np.where((x>=a)&(x<=b),1/(b-a),0.)
    if name=='exponential':return np.where(x>=0,lam*np.exp(-lam*np.maximum(x,0)),0.)
    def mass(k):
        if k<0 or k!=int(k):return 0.
        k=int(k)
        if name=='binomial':return comb(n,k)*q**k*(1-q)**(n-k) if k<=n else 0.
        if name=='poisson':return math.exp(-lam+k*math.log(lam)-math.lgamma(k+1)) if lam>0 else float(k==0)
        N,K,m=p.get('N',20),p.get('K',7),p.get('m',5);return comb(K,k)*comb(N-K,m-k)/comb(N,m)
    return np.vectorize(mass,otypes=[float])(x)
def cdf(name,x,**p):
    x=np.asarray(x,float)
    if name=='normal':return .5*(1+np.vectorize(math.erf)((x-p.get('mu',0))/(p.get('sigma',1)*np.sqrt(2))))
    if name=='uniform':return np.clip((x-p.get('a',0))/(p.get('b',1)-p.get('a',0)),0,1)
    if name=='exponential':return 1-np.exp(-p.get('lam',1)*np.maximum(x,0))
    return np.vectorize(lambda v:pdf(name,np.arange(max(0,math.floor(v)+1)),**p).sum(),otypes=[float])(x)
def sample(name,size,seed=42,**p):
    r=np.random.default_rng(seed);u=r.random(size)
    if name=='uniform':return p.get('a',0)+(p.get('b',1)-p.get('a',0))*u
    if name=='exponential':return -np.log1p(-u)/p.get('lam',1)
    if name=='normal':return r.normal(p.get('mu',0),p.get('sigma',1),size)
    if name=='binomial':return r.binomial(p.get('n',10),p.get('p',.5),size)
    if name=='hypergeometric':
        N,K,m=p.get('N',20),p.get('K',7),p.get('m',5)
        return r.hypergeometric(K,N-K,m,size)
    if name=='poisson': return r.poisson(p.get('lam',1),size)
    raise ValueError('Unknown distribution')
def discrete(x,p):
    x,p=np.asarray(x),np.asarray(p);i=np.argsort(x);x,p=x[i],p[i];m=x@p
    return dict(mean=m,var=((x-m)**2)@p,mode=x[np.argmax(p)],median=x[np.searchsorted(np.cumsum(p),.5)])
def joint(x,y,P):
    x,y,P=np.asarray(x),np.asarray(y),np.asarray(P);px=P.sum(1);py=P.sum(0);a=discrete(x,px);b=discrete(y,py);cov=(x-a['mean'])@P@(y-b['mean']);den=a['var']+b['var']-2*cov
    return dict(px=px,py=py,mean_x=a['mean'],mean_y=b['mean'],var_x=a['var'],var_y=b['var'],cov=cov,corr=cov/np.sqrt(a['var']*b['var']),conditional=np.divide(P@y,px,out=np.full_like(px,np.nan,dtype=float),where=px>0),min_s=np.clip((b['var']-cov)/den,0,1) if den>0 else .5)
def mvnormal(mu,C,n,seed=42):return np.random.default_rng(seed).normal(size=(n,len(mu)))@cholesky(C).T+mu
def naive_bayes(X,y,z,alpha=1):
    X,y,z=np.asarray(X),np.asarray(y),np.asarray(z);scores=[];classes=np.unique(y)
    for c in classes:
        A=X[y==c];s=np.log(len(A)/len(X))
        for j,v in enumerate(z):s+=np.log((np.sum(A[:,j]==v)+alpha)/(len(A)+alpha*len(np.unique(np.append(X[:,j],v)))))
        scores.append(s)
    return classes[np.argmax(scores)],np.exp(scores-np.max(scores))/np.exp(scores-np.max(scores)).sum()
