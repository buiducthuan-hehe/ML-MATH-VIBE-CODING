import numpy as np
from scipy.stats import norm,t,chi2
from .ch1 import inverse

def stats(x,counts=None):
    x=np.asarray(x,float);w=np.ones(len(x)) if counts is None else np.asarray(counts,float);n=w.sum()
    if x.ndim!=1 or w.shape!=x.shape or not np.all(np.isfinite(x)) or not np.all(np.isfinite(w)) or np.any(w<0) or n<=1:
        raise ValueError("Statistics including unbiased variance require finite data and total count > 1")
    m=x@w/n;s=((x-m)**2)@w
    return dict(n=n,mean=m,var=s/n,var_unbiased=s/(n-1),std=np.sqrt(s/(n-1)))
def covariance(X,ddof=1):
    X=np.asarray(X,float);Z=X-X.mean(0);return Z.T@Z/(len(X)-ddof)
def ci(x,confidence=.95,kind='mean',sigma=None,side='two'):
    x=np.asarray(x,float);n=len(x);s=stats(x);a=1-confidence;tail=a/2 if side=='two' else a
    if kind=='variance':
        v=(n-1)*s['var_unbiased'];return [0 if side=='upper' else v/chi2.ppf(1-tail,n-1),float('inf') if side=='lower' else v/chi2.ppf(tail,n-1)]
    if kind=='proportion':m=x.mean();se=np.sqrt(m*(1-m)/n);q=norm.ppf(1-tail)
    else:m=s['mean'];se=(sigma if sigma is not None else s['std'])/np.sqrt(n);q=norm.ppf(1-tail) if sigma is not None else t.ppf(1-tail,n-1)
    return [-float('inf') if side=='upper' else m-q*se,float('inf') if side=='lower' else m+q*se]
def coverage(n=20,reps=10000,confidence=.95,seed=42):
    X=np.random.default_rng(seed).normal(size=(reps,n));m=X.mean(1);s=X.std(1,ddof=1);q=t.ppf((1+confidence)/2,n-1);return float(np.mean(abs(m)<=q*s/np.sqrt(n))),float(np.mean(X.var(1))),float(np.mean(s*s))
def ols(X,y):
    X,y=np.asarray(X,float),np.asarray(y,float);return inverse(X.T@X)@X.T@y
def mle(x,kind='normal'):
    x=np.asarray(x)
    if kind=='normal':return x.mean(),x.var()
    if kind=='multivariate':return x.mean(0),covariance(x,0)
    if kind=='categorical':return np.unique(x,return_counts=True)[1]/len(x)
    if kind=='exponential':return 1/x.mean()
    return x.mean()
def map_beta(m,n,a,b):
    u,v=m+a,n-m+b
    if u>1 and v>1:return (u-1)/(u+v-2)
    if u<=1 and v>1:return 0.
    if v<=1 and u>1:return 1.
    raise ValueError('MAP not unique or boundary modes; inspect posterior')
def gaussian_classifier(X,y,z):
    X,y,z=np.asarray(X,float),np.asarray(y),np.asarray(z,float);from .ch1 import det_elim
    scores=[];classes=np.unique(y)
    for c in classes:
        A=X[y==c];m,C=mle(A,'multivariate');C=C+1e-6*np.eye(X.shape[1]);d=z-m;scores.append(np.log(len(A)/len(X))-.5*(np.log(det_elim(C))+d@inverse(C)@d))
    return classes[np.argmax(scores)]
