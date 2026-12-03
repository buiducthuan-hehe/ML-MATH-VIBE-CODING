import numpy as np
from scipy import stats
from mlmath import advanced as a,ch1,ch2,ch4,ch6

def test_eigenspaces():
    for M in (np.array([[2,1],[0,3]]),np.array([[0,-1],[1,0]]),np.array([[2,1],[0,2]])):
        for z,V in a.eigenspaces(M):
            assert V.shape[1]>0 and np.allclose(M@V,z*V)
            assert min(abs(np.linalg.eigvals(M)-z))<1e-6

def test_basis_change():
    B=np.array([[1,2],[0,1]]); S=np.array([[2,0],[1,3]]); u=np.array([3,4]); P,v=ch2.change_basis(B,S,u)
    assert np.allclose(B@P,S) and np.allclose(B@v,S@u)

def test_chain_product():
    for x in ([1,2,3],[-.5,0,.7],[0,0,0]):
        J,N,g,h=a.chain_product(x); assert np.allclose(J,N,atol=1e-7); assert np.linalg.norm(g-h)/max(1,np.linalg.norm(g))<1e-6

def test_hypergeom():
    k=np.arange(-1,8); assert np.allclose(ch4.pdf('hypergeometric',k,N=20,K=7,m=5),stats.hypergeom.pmf(k,20,7,5))
    assert np.allclose(ch4.cdf('hypergeometric',k,N=20,K=7,m=5),stats.hypergeom.cdf(k,20,7,5))

def test_ascent():
    w,_,values=a.ascent(lambda z:-np.sum((z-3)**2),lambda z:-2*(z-3),[0,1]); assert np.allclose(w,[3,3],atol=1e-6); assert np.all(np.diff(values)>=-1e-12)

def test_mle():
    X=np.array([[0,1],[1,3],[4,0],[2,4]]); m,C=ch6.mle(X,'multivariate'); assert np.allclose(m,[1.75,2]); assert np.allclose(C,np.cov(X,rowvar=False,bias=True)); assert np.allclose(ch6.mle([0,0,1,2],'categorical'),[.5,.25,.25])

def test_one_sided():
    r=a.coverage_sides(); assert all(.90<v<.99 for s in r.values() for v in s.values())

def test_six_convex_examples():
    for name,label,r in a.convex_examples():
        expected=label!='Không lồi'; assert r['jensen']==expected and r['hessian']==expected
        if label=='Lồi chặt': assert r['min_eigen']>1
