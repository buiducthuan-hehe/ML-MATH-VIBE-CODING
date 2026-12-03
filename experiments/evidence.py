"""Reproducible independent exercises and plots for all six chapters."""
import json, time
from pathlib import Path
import numpy as np
from scipy import stats, optimize, linalg
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mlmath import ch1 as a,ch2 as b,ch3 as c,ch4 as d,ch5 as e,ch6 as f
ROOT=Path(__file__).resolve().parents[1]/'outputs'/'evidence'
def verify(actual,expected,tol=1e-6):
    actual,expected=np.asarray(actual),np.asarray(expected)
    err=float(np.max(np.abs(actual-expected)))
    return dict(actual=actual.tolist(),oracle=expected.tolist(),max_error=err,passed=bool(np.allclose(actual,expected,atol=tol,rtol=tol)))
def save(name):
    plt.tight_layout();plt.savefig(ROOT/(name+'.png'),dpi=160);plt.close()
def run():
    ROOT.mkdir(parents=True,exist_ok=True); rng=np.random.default_rng(42); out={}
    A=np.array([[2,1,0,0],[0,3,1,0],[0,0,4,1],[0,0,0,5.]])
    X=np.c_[np.ones(4),[1,2,3,4]]; y=np.array([3,5,7,9])
    sizes=list(range(2,8)); times=[]
    for n in sizes:
        M=rng.normal(size=(n,n)); row=[]
        for fun in (a.det_laplace,a.det_elim):
            t=time.perf_counter();v=fun(M);row.append(time.perf_counter()-t);assert np.isclose(v,np.linalg.det(M))
        times.append(row)
    M=np.array([[1,1],[1,1+1e-8]])
    out['1']={'basic':verify([a.det_elim(A),a.rank(A)],[120,4]),'ml':verify(a.inverse(X.T@X)@X.T@y,[1,2]),'near_singular':verify(M@a.inverse(M),np.eye(2)),'condition':float(np.linalg.cond(M)),'benchmark':times}
    plt.semilogy(sizes,times);plt.legend(['Laplace','Elimination']);plt.xlabel('Matrix size');plt.ylabel('Seconds');save('ch1_benchmark')
    B=np.array([[1,1,0],[1,0,1],[0,1,1],[1,0,0.]]) ;Q=b.gram_schmidt(B)
    D=np.array([[1,2],[2,4],[3,6],[4,8.]]) ;Z,v,U=b.pca(D,1)
    out['2']={'basic':verify(Q.T@Q,np.eye(3)),'span':verify(Q@Q.T@B,B),'ml':verify(v,np.linalg.eigvalsh(np.cov(D,rowvar=False))[::-1]),'kernel':verify(np.array([[1,2,3],[2,4,6]])@b.kernel([[1,2,3],[2,4,6]]),np.zeros((2,2))),'diagonal_power':verify(U@np.diag(v**2)@U.T,np.linalg.matrix_power(np.cov(D,rowvar=False),2))}
    theta=np.linspace(0,2*np.pi,500); V=np.array([np.cos(theta),np.sin(theta)])
    for p in [1,2,4,np.inf]:
        W=V/np.linalg.norm(V,ord=p,axis=0);plt.plot(*W,label=f'p={p}')
    plt.axis('equal');plt.legend();save('ch2_unit_balls')
    fun=lambda z:np.exp(z[0])+z[1]**3; x=np.array([.4,.6]); exact=np.array([np.exp(.4),1.08]); H=np.diag([np.exp(.4),3.6]); hs=np.logspace(-1,-10,10)
    err=[[np.linalg.norm(c.gradient(fun,x,h,central=k)-exact) for k in (False,True)] for h in hs]
    out['3']={'basic':verify(c.hessian(fun,x),H),'ml':verify(c.loss_grad(X,y,[0,0]),[-48,-140]),'chain':verify(c.jacobian(lambda z:np.array([z[0]+z[1],z[1]-z[2]]),[1,2,3]),[[1,1,0],[0,1,-1]]),'product':verify(c.gradient(lambda z:np.dot(z,z**2),x),3*x*x),'delta':hs.tolist(),'errors':err}
    plt.loglog(hs,err);plt.legend(['Forward','Central']);plt.xlabel('delta');plt.ylabel('Gradient error');save('ch3_delta')
    steps=np.logspace(-1,-3,20);plt.loglog(steps,[[abs(c.taylor(fun,x,x+h,k)-fun(x+h)) for k in [1,2]] for h in steps]);plt.legend(['Taylor 1','Taylor 2']);save('ch3_taylor')
    total,post=d.bayes([.4,.6],[.1,.2]); sample=rng.exponential(1,size=(10000,30)); means=sample.mean(1); labels=rng.choice(2,100000,p=[.4,.6]); event=rng.random(len(labels))<np.array([.1,.2])[labels]; posterior=np.bincount(labels[event],minlength=2)/event.sum(); pred,prob=d.naive_bayes([[0],[0],[1],[1]],[0,0,1,1],[1]);
    out['4']={'basic':verify(post,[.25,.75]),'evidence':total,'monte_carlo':verify(posterior,post,.025),'ml':verify(prob,[.25,.75]),'prediction':int(pred),'risk':{'constant':d.discrete([2],[1]),'variable':d.discrete([0,4],[.5,.5])},'markov':{'empirical':float(np.mean(sample>=3)),'bound':1/3},'chebyshev':{'empirical':float(np.mean(abs(sample-1)>=2)),'bound':.25}}
    plt.hist(means,bins=40,density=True,alpha=.65);grid=np.linspace(.3,1.8,200);plt.plot(grid,stats.norm.pdf(grid,1,1/np.sqrt(30)));plt.xlabel('Sample mean');save('ch4_clt')
    fun=lambda z:z[0]**2+3*z[1]**2; grad=lambda z:np.array([2*z[0],6*z[1]]); H=lambda z:np.diag([2.,6.]); methods={}; grid=np.linspace(-5,5,150); xx,yy=np.meshgrid(grid,grid);plt.contour(xx,yy,xx**2+3*yy**2,levels=15)
    for name,kw in [('fixed',{}),('decay',{'mode':'decay'}),('backtracking',{'mode':'backtracking'}),('momentum',{'momentum':.5}),('Newton',{'H':H,'lr':1})]:
        z,path,loss=e.optimize(fun,grad,[4,-3],**kw);methods[name]={'iterations':len(loss)-1,'loss':float(loss[-1]),'solution':z.tolist()};plt.plot(*path.T,marker='.',label=name)
    plt.legend();save('ch5_contours')
    t=e.transport([[50,80],[100,40]],[1000,800],[800,600]); lf,lg,lH=e.logistic(X,[0,0,1,1]); w=e.optimize(lf,lg,[0,0],lr=1,H=lH)[0]
    out['5']={'basic':verify(e.lp([-3,-2,0,0],[[1,1,1,0],[2,1,0,1]],[4,5])[0],[1,3,0,0]),'slide_transport':verify(t['total_cost'],64000),'ml':verify(w,optimize.minimize(lf,[0,0],jac=lg,tol=1e-10).x),'methods':methods,'lagrange':verify(e.lagrange(np.eye(2),[0,0],[[1,1]],[2]),optimize.minimize(lambda z:.5*z@z,[0.,0.],constraints=[{'type':'eq','fun':lambda z:z.sum()-2}]).x)}
    samples=rng.normal(size=(10000,30)); m=samples.mean(1);s=samples.std(1,ddof=1);n=30; z=stats.norm.ppf(.975);q=stats.t.ppf(.975,n-1); ss=(n-1)*s*s; bern=rng.binomial(n,.4,10000)/n
    cover={'known_mean':float(np.mean(abs(m)<=z/np.sqrt(n))),'unknown_mean':float(np.mean(abs(m)<=q*s/np.sqrt(n))),'variance':float(np.mean((ss/stats.chi2.ppf(.975,n-1)<=1)&(ss/stats.chi2.ppf(.025,n-1)>=1))),'proportion_wald':float(np.mean(abs(bern-.4)<=z*np.sqrt(bern*(1-bern)/n)))}
    data=np.array([2,3,4,5,6,7,8]);opt=optimize.minimize(lambda w:-np.sum(stats.norm.logpdf(data,w[0],np.exp(w[1]))),[0.,0.]); counts=[10,100,1000];maps=[f.map_beta(int(.7*n),n,2,2) for n in counts]
    out['6']={'basic':verify(f.stats(data)['mean'],5),'ml':verify(f.ols(X,y),[1,2]),'coverage':cover,'mle_numeric':verify(f.mle(data),[opt.x[0],np.exp(2*opt.x[1])],1e-4),'map':maps,'grouped':f.stats([5,15,25],[2,4,2])}
    plt.semilogx(counts,maps,'o-',label='MAP');plt.axhline(.7,label='MLE');plt.legend();plt.xlabel('n');save('ch6_map')
    from web.app import clean
    return clean(out)
if __name__=='__main__':
    out=run();(ROOT/'results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(out,ensure_ascii=False,indent=2))
