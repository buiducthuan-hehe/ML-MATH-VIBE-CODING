import numpy as np
import pytest
from scipy import stats, optimize
from mlmath import ch1 as a,ch2 as b,ch3 as c,ch4 as d,ch5 as e,ch6 as f
from web.app import CASES,run
@pytest.mark.parametrize('n',[2,3,5])
def test_inverse(n):
    A=np.random.default_rng(n).normal(size=(n,n));assert np.allclose(a.inverse(A),np.linalg.inv(A));assert np.allclose(a.multiply(A,a.inverse(A)),np.eye(n));assert np.allclose(a.det_laplace(A),np.linalg.det(A));assert np.allclose(a.det_elim(A),np.linalg.det(A))
def test_singular():
    with pytest.raises(ValueError):a.inverse([[1,2],[2,4]])
def test_pivot():assert np.allclose(a.inverse([[0,1],[1,0]]),[[0,1],[1,0]])
def test_rectangular():
    A=np.array([[1,2,3],[2,4,6]]);assert a.rank(A)==1;assert np.allclose(a.multiply(A,A.T),A@A.T);assert np.allclose(A@b.kernel(A),0)
def test_adjugate():assert np.allclose(a.inverse_adj([[2,1],[1,2]]),np.linalg.inv([[2,1],[1,2]]))
def test_eigen():
    A=np.random.default_rng(2).normal(size=(5,5));A=A+A.T;v,Q=b.eigen_symmetric(A);assert np.allclose(v,np.linalg.eigvalsh(A));assert np.allclose(A@Q,Q*v);assert np.allclose(Q.T@Q,np.eye(5))
def test_cholesky():
    A=np.array([[4,2],[2,3]]);assert np.allclose(b.cholesky(A),np.linalg.cholesky(A));assert b.positive(A)
    with pytest.raises(ValueError):b.cholesky([[1,2],[2,1]])
def test_gram():
    A=np.array([[1,1],[1,0],[0,1]]);Q=b.gram_schmidt(A);assert np.allclose(Q.T@Q,np.eye(2));assert np.allclose(Q@Q.T@A,A)
    with pytest.raises(ValueError):b.gram_schmidt([[1,2],[2,4]])
@pytest.mark.parametrize('name,fn,x,g',c.derivative_cases())
def test_derivatives(name,fn,x,g):assert np.allclose(c.gradient(fn,x),g(x),atol=1e-6)
def test_hessian():assert np.allclose(c.hessian(lambda x:x@x,[1.,2.]),2*np.eye(2),atol=1e-6)
@pytest.mark.parametrize('name,dist',[('normal',stats.norm()),('uniform',stats.uniform()),('exponential',stats.expon()),('binomial',stats.binom(10,.5)),('poisson',stats.poisson(1)),('hypergeometric',stats.hypergeom(20,7,5))])
def test_distribution(name,dist):
    x=np.arange(-2,12);assert np.allclose(d.cdf(name,x),dist.cdf(x));assert np.allclose(d.pdf(name,x),(dist.pmf if hasattr(dist,'pmf') else dist.pdf)(x))
def test_bayes():assert np.allclose(d.bayes([.5,.5],[.2,.8])[1],[.2,.8])
def test_mvn():
    X=d.mvnormal(np.array([1.,2.]),[[2,.5],[.5,1]],30000);assert np.allclose(X.mean(0),[1,2],atol=.04);assert np.allclose(np.cov(X,rowvar=False),[[2,.5],[.5,1]],atol=.06)
@pytest.mark.parametrize('mode',['fixed','decay','backtracking'])
def test_gd(mode):
    z,_,_=e.optimize(lambda x:x@x,lambda x:2*x,[2.,3.],.2,500,mode);assert np.linalg.norm(z)<1e-4
def test_lp():
    z,v,res=e.lp([-3,-2,0,0],[[1,1,1,0],[2,1,0,1]],[4,5]);assert np.allclose(res,0);assert np.isclose(v,-9)
def test_qp():
    pytest.importorskip('cvxopt');assert np.allclose(e.qp([3,2],[[1,0],[0,1],[-1,0],[0,-1]],[1,1,0,0]),[1,1],atol=1e-5)
def test_ols():
    X=np.array([[1,1],[1,2],[1,3]]);y=np.array([2,4,7]);assert np.allclose(f.ols(X,y),np.linalg.lstsq(X,y,rcond=None)[0])
def test_stats():assert np.isclose(f.stats([1,2,3])['var_unbiased'],np.var([1,2,3],ddof=1))
def test_coverage():
    rate,biased,unbiased=f.coverage();assert abs(rate-.95)<.015;assert abs(biased-.95)<.02;assert abs(unbiased-1)<.02
@pytest.mark.parametrize('ch',list(CASES))
def test_demo(ch):
    result=run(ch,CASES[ch][1]);assert result['results']
    def inspect(x):
        if isinstance(x,dict):
            if 'pass' in x:assert x['pass'],x
            for v in x.values():inspect(v)
    inspect(result)
