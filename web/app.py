"""Local JSON API; browser sends editable inputs to actual Python functions."""
import json, pathlib, sys, time, re, html
from urllib.parse import urlsplit
from http.server import BaseHTTPRequestHandler, HTTPServer
import numpy as np
from scipy import stats, optimize
from mlmath import ch1 as a,ch2 as b,ch3 as c,ch4 as d,ch5 as e,ch6 as f
ROOT=pathlib.Path(__file__).resolve().parent
CASES={
'1':('Ma trận và định thức',{'A':[[1,2,-1],[1,2,1],[2,3,0]],'B':[[1,0,0],[0,1,0],[0,0,1]],'k':2}),
'2':('Không gian vector',{'A':[[3,-2,0],[-2,3,0],[0,0,5]],'X':[[1,2,3],[2,3,4],[4,1,3],[5,4,1]],'k':2,'p':2}),
'3':('Giải tích ma trận',{'x':[1,2],'delta':0.00001,'X':[[1,2],[2,1],[3,2]],'y':[3,4,6]}),
'4':('Xác suất',{'prior':[.3,.4,.3],'likelihood':[.02,.04,.06],'n':10000,'seed':42,'distribution':'normal','mu':0,'sigma':1,'lam':2,'p':.4,'trials':10}),
'5':('Tối ưu hóa',{'x':[4,-3],'lr':.1,'steps':100,'mode':'backtracking','momentum':0,'cost':[[50,80],[100,40]],'supply':[1000,800],'demand':[800,600]}),
'6':('Ước lượng',{'x':[2,3,4,5,6,7,8],'confidence':.95,'n':20,'reps':10000,'success':7,'trials':10,'alpha':2,'beta':2,'X':[[1,1],[1,2],[1,3],[1,4]],'y':[3,5,7,9]}),
'5a':('5A · Bài toán vận tải',{'cost':[[50,80],[100,40]],'supply':[1000,800],'demand':[800,600]}),
'5b':('5B · Điểm gần nhất tới đa giác lồi',{'point':[3,2],'G':[[1,0],[0,1],[-1,0],[0,-1]],'h':[1,1,0,0]}),
'7':('Pipeline ML',{'X':[[1,2,1],[2,1,2],[1,3,2],[2,2,1],[6,5,6],[5,6,5],[7,5,6],[6,7,5],[1,1,2],[7,6,7],[2,1,1],[6,6,7]],'y':[0,0,0,0,1,1,1,1,0,1,0,1],'k':2,'lr':.5,'steps':100,'seed':42})}
def check(actual,oracle):
    x,y=np.asarray(actual),np.asarray(oracle);return {'actual':actual,'oracle':oracle,'max_error':float(np.max(abs(x-y))) if x.size else 0,'pass':bool(np.allclose(x,y,rtol=1e-5,atol=1e-6))}
def run(ch,p):
    r={}; series={}
    if ch=='1':
        A,B=np.array(p['A'],float),np.array(p['B'],float)
        if len(A)>7:raise ValueError('Demo tối đa 7 hàng để giới hạn Laplace')
        r['matrix_types']=a.kinds(A);r['rank']=check(a.rank(A),np.linalg.matrix_rank(A));r['transpose']=check(a.transpose(A),A.T);r['multiply']=check(a.multiply(A,B),A@B);r['add']=check(a.add(A,B),A+B)
        t=time.perf_counter();v=a.det_laplace(A);t1=time.perf_counter()-t;t=time.perf_counter();w=a.det_elim(A);t2=time.perf_counter()-t;r['det_laplace']=check(v,np.linalg.det(A));r['det_elimination']=check(w,np.linalg.det(A));r['time_seconds']={'Laplace':t1,'elimination':t2};r['rref']=a.rref(A)[0]
        if a.rank(A)==len(A):r['inverse_gauss_jordan']=check(a.inverse(A),np.linalg.inv(A));r['inverse_adjugate']=check(a.inverse_adj(A),np.linalg.inv(A));r['A_times_inverse']=check(a.multiply(A,a.inverse(A)),np.eye(len(A)))
        else:r['inverse']='Ma trận suy biến'
        if abs(int(p['k']))>30:raise ValueError('Giới hạn |k| ≤ 30')
        r['power']=check(a.power(A,p['k']),np.linalg.matrix_power(A,int(p['k'])));r['ML_OLS']=check(f.ols(np.array([[1,1],[1,2],[1,3]]),[3,5,7]),[1,2])
    elif ch=='2':
        A,X=np.array(p['A'],float),np.array(p['X'],float);r['basis']=b.basis(A);r['rank']=check(a.rank(A),np.linalg.matrix_rank(A));r['norms']=b.norms(A,p['p']);r['kernel']=b.kernel(A);r['rank_nullity']=check(a.rank(A)+b.kernel(A).shape[1],A.shape[1]);r['characteristic']=check(b.characteristic(A),(-1)**len(A)*np.poly(A));v,Q=b.eigen_symmetric(A);r['eigenvalues']=check(v,np.linalg.eigvalsh(A));r['eigen_equation']=check(A@Q,Q*v);r['orthogonal']=check(Q.T@Q,np.eye(len(A)));r['positive_definite']=b.positive(A)
        if b.positive(A):r['cholesky']=check(b.cholesky(A),np.linalg.cholesky(A))
        if a.rank(A)==len(A):G=b.gram_schmidt(A);r['gram_schmidt']=G;r['Q_T_Q']=check(G.T@G,np.eye(len(A)));r['change_basis']=b.change_basis(A,np.eye(len(A)),np.ones(len(A)))
        Z,v,Q=b.pca(X,int(p['k']));r['PCA_projection']=Z;r['PCA_eigenvalues']=check(v,np.linalg.eigvalsh(np.cov(X,rowvar=False))[::-1]);series={'PCA component variance':v.tolist()}
    elif ch=='3':
        x=np.array(p['x'],float);h=float(p['delta']);fun=lambda z:z[0]**2-2*z[0]*z[1]+2*z[1]**2;H=np.array([[2,-2],[-2,4]]);r['gradient']=check(c.gradient(fun,x,h),H@x);r['hessian']=check(c.hessian(fun,x),H);r['eight_derivatives']={name:check(c.gradient(fn,z),g(z)) for name,fn,z,g in c.derivative_cases()};r['jacobian_chain']=check(c.jacobian(lambda z:np.array([z[1]+z[0],z[2]-z[0]]),np.array([1.,2.,3.])),[[1,1,0],[-1,0,1]]);X,y=np.array(p['X'],float),np.array(p['y'],float);r['ML_gradient']=check(c.loss_grad(X,y,x),c.gradient(lambda w:c.loss(X,y,w),x));r['ML_hessian']=c.loss_hessian(X);hs=np.logspace(-1,-10,10);r['delta_values']=hs;series={'forward error':[max(abs(c.gradient(fun,x,z,False)-H@x)) for z in hs],'central error':[max(abs(c.gradient(fun,x,z)-H@x)) for z in hs]};r['Taylor2']=check(c.taylor(fun,x,x+.1),fun(x+.1))
    elif ch=='4':
        prior,lik=np.array(p['prior']),np.array(p['likelihood']);total,post=d.bayes(prior,lik);r['total_probability']=total;r['posterior']=post;n=min(int(p['n']),200000);rng=np.random.default_rng(int(p['seed']));cls=rng.choice(len(prior),n,p=prior);event=rng.random(n)<lik[cls];r['Monte_Carlo']={'observations':int(event.sum()),'posterior':np.bincount(cls[event],minlength=len(prior))/max(1,event.sum())};name=p['distribution'];params=dict(mu=p['mu'],sigma=p['sigma'],lam=p['lam'],p=p['p'],n=int(p['trials']));dist={'normal':stats.norm(loc=p['mu'],scale=p['sigma']),'poisson':stats.poisson(p['lam']),'binomial':stats.binom(p['trials'],p['p']),'uniform':stats.uniform(),'exponential':stats.expon(scale=1/p['lam'])}[name];grid=np.arange(0,15) if name in ('poisson','binomial') else np.linspace(-3,6,40);r['cdf']=check(d.cdf(name,grid,**params),dist.cdf(grid));r['pmf_pdf']=check(d.pdf(name,grid,**params),(dist.pmf if name in ('poisson','binomial') else dist.pdf)(grid));s=d.sample(name,n,int(p['seed']),**params);r['sample_mean']=s.mean();r['sample_variance']=s.var();r['theory_mean']=dist.mean();r['theory_variance']=dist.var();r['joint']=d.joint([0,1],[0,1],[[.3,.2],[.1,.4]]);r['Naive_Bayes']=d.naive_bayes([[0,0],[0,1],[1,0],[1,1]],[0,0,1,1],[1,0]);r['Chebyshev']={'empirical':np.mean(abs(s-dist.mean())>=2*np.sqrt(dist.var())),'bound':.25};r['Markov']={'empirical':np.mean(s*s>=4*np.mean(s*s)),'bound':.25};mv=d.mvnormal(np.array([1,2]),[[2,.5],[.5,1]],n,int(p['seed']));r['multivariate_mean']=mv.mean(0);r['multivariate_covariance']=np.cov(mv,rowvar=False);series={'histogram counts':np.histogram(s,bins=25)[0].tolist(),'running mean':np.cumsum(s)[np.linspace(0,n-1,40,dtype=int)]/(np.linspace(0,n-1,40,dtype=int)+1)}
    elif ch=='5':
        x=np.array(p['x'],float);fun=lambda x:x[0]**2+3*x[1]**2;g=lambda x:np.array([2*x[0],6*x[1]]);H=lambda x:np.diag([2.,6.]);z,path,L=e.optimize(fun,g,x,p['lr'],min(2000,int(p['steps'])),p['mode'],p['momentum']);r['GD_solution']=z;r['GD_loss']=L[-1];r['GD_gradient_norm']=np.linalg.norm(g(z));r['Newton_solution']=check(e.optimize(fun,g,x,1,20,H=H)[0],[0,0]);r['trajectory']=path;series={'GD loss':L.tolist()};r['convexity']={name:e.convex(fn) for name,fn in [('quadratic',fun),('constant',lambda x:0.),('linear',lambda x:x.sum()),('exp',lambda x:np.exp(x).sum()),('negative quadratic',lambda x:-x@x),('sine',lambda x:np.sin(x).sum())]};r['transport']=e.transport(p['cost'],p['supply'],p['demand']);r['second_LP']=e.lp([-3,-2,0,0],[[1,1,1,0],[2,1,0,1]],[4,5]);r['lagrange']=check(e.lagrange(np.eye(2),[0,0],[[1,1]],[2]),[1,1]);
        try:r['QP']=e.qp([3,2],[[1,0],[0,1],[-1,0],[0,-1]],[1,1,0,0])
        except ImportError:r['QP']='Cần cài cvxopt'
        lf,lg,lH=e.logistic([[1,0],[1,1],[1,2],[1,3]],[0,0,1,1]);w=e.optimize(lf,lg,[0,0],1,50,H=lH)[0];r['ML_logistic']=check(w,optimize.minimize(lf,[0,0],jac=lg,tol=1e-10).x)
    elif ch=='5a':
        r['Vận tải']=e.transport(p['cost'],p['supply'],p['demand'])
    elif ch=='5b':
        r['Quy hoạch toàn phương']=e.nearest_polygon(p['point'],p['G'],p['h'])
    elif ch=='6':
        x=np.array(p['x'],float);r['statistics']=f.stats(x);r['variance']=check(f.stats(x)['var_unbiased'],np.var(x,ddof=1));r['CI_mean']=f.ci(x,p['confidence']);r['CI_variance']=f.ci(x,p['confidence'],'variance');r['coverage'],r['bias_var'],r['unbiased_var']=f.coverage(min(int(p['n']),200),min(50000,int(p['reps'])),p['confidence']);X,y=np.array(p['X'],float),np.array(p['y'],float);r['OLS']=check(f.ols(X,y),np.linalg.lstsq(X,y,rcond=None)[0]);r['MLE_normal']=check(f.mle(x),(stats.norm.fit(x)[0],stats.norm.fit(x)[1]**2));r['MLE_poisson']=f.mle(x,'poisson');r['MLE_multivariate']=f.mle(X,'multivariate');r['MLE_categorical']=f.mle(x,'categorical');r['MAP']=f.map_beta(p['success'],p['trials'],p['alpha'],p['beta']);r['MLE_Bernoulli']=p['success']/p['trials'];r['CI_proportion']=f.ci(np.r_[np.ones(int(p['success'])),np.zeros(int(p['trials']-p['success']))],p['confidence'],'proportion');series={'observed':y.tolist(),'OLS prediction':(X@f.ols(X,y)).tolist()}
    elif ch=='7':
        X,y=np.array(p['X'],float),np.array(p['y']);rng=np.random.default_rng(p['seed']);train=np.concatenate([rng.permutation(np.flatnonzero(y==j))[:-1] for j in [0,1]]);test=np.setdiff1d(np.arange(len(y)),train);mu=X[train].mean(0);std=X[train].std(0);std[std==0]=1;Z=(X-mu)/std;_,v,Q=b.pca(Z[train],p['k']);P=(Z-Z[train].mean(0))@Q[:,:p['k']];D=np.c_[np.ones(len(P)),P];lf,lg,lH=e.logistic(D[train],y[train]);w,_,L=e.optimize(lf,lg,np.zeros(D.shape[1]),p['lr'],p['steps'],'backtracking');prob=np.exp(-np.logaddexp(0,-D[test]@w));pred=(prob>=.5).astype(int);r={'train_indices':train,'test_indices':test,'train_mean':mu,'train_std':std,'PCA_variance':v,'weights':w,'test_probability':prob,'test_prediction':pred,'test_actual':y[test],'accuracy':np.mean(pred==y[test]),'Gaussian_MLE_prediction':[f.gaussian_classifier(P[train],y[train],z) for z in P[test]],'warning':'Tiny synthetic dataset; demo only, not generalization evidence'};series={'training loss':L.tolist()}
    return {'results':r,'series':series}
def clean(v):
    if isinstance(v,np.ndarray):return clean(v.tolist())
    if isinstance(v,np.generic):return clean(v.item())
    if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
    if isinstance(v,(tuple,list)):return [clean(x) for x in v]
    if isinstance(v,float) and not np.isfinite(v):return str(v)
    return v
class Handler(BaseHTTPRequestHandler):
    def send_json(self,data,status=200):
        raw=json.dumps(clean(data),ensure_ascii=False).encode()
        try:
            self.send_response(status)
            self.send_header('Content-Type','application/json; charset=utf-8')
            self.send_header('Content-Length',str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
        except (ConnectionError, OSError):
            self.close_connection=True
    def send_page(self, data, status=200):
        raw=data.encode('utf-8') if isinstance(data,str) else data
        try:
            self.send_response(status);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
        except OSError:self.close_connection=True
    def do_GET(self):
        path=urlsplit(self.path).path
        outputs=ROOT.parent/'outputs'
        if path=='/api/cases':return self.send_json(CASES)
        logs=sorted(outputs.glob('pytest*.txt'),key=lambda p:p.stat().st_mtime,reverse=True)
        if path in ('/tests','/api/test-summary'):
            raw=logs[0].read_bytes() if logs else b''
            log=raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig',errors='replace')
            m=re.findall(r'\d+ passed',log)
            if path=='/api/test-summary':return self.send_json({'summary':m[-1] if m else None})
            return self.send_page('<meta charset="utf-8"><title>Kiểm thử</title><style>body{font:16px system-ui;background:#eef3f7;color:#17324b;padding:30px}pre{background:white;padding:20px;white-space:pre-wrap}</style><a href="/">← Trang chủ</a><h1>Kết quả kiểm thử đã lưu</h1><p>'+html.escape(logs[0].name if logs else 'Chưa có log')+'</p><pre>'+html.escape(log)+'</pre>')
        routes={'/':ROOT/'studio.html','/index.html':ROOT/'studio.html','/demo':ROOT/'index.html','/pilot':ROOT/'pilot.html','/evidence':outputs/'evidence_report.html','/advanced':outputs/'advanced_evidence.html'}
        if path in routes:
            file=routes[path]
            if not file.is_file():return self.send_page('<meta charset="utf-8"><a href="/">Trang chủ</a><p>Chưa có báo cáo. Chạy python -m experiments.report và python -m experiments.advanced_report.</p>',404)
            if path in ('/evidence','/advanced'):
                page=file.read_text(encoding='utf-8')
                page=page.replace('<header>', '<header><a href="/" style="color:white;display:block;margin-bottom:12px">← Trang chủ ML Math Studio</a>',1)
                return self.send_page(page)
            return self.send_page(file.read_bytes())
        self.send_error(404)
    def do_POST(self):
        try:
            n=int(self.headers['Content-Length']);
            if n>100000:raise ValueError('Input too large')
            payload=json.loads(self.rfile.read(n))
            if urlsplit(self.path).path=='/api/pilot':
                A,B=(np.asarray(payload[k],float) for k in ('A','B'))
                if any(v.ndim!=2 or not 1<=min(v.shape)<=max(v.shape)<=12 or not np.isfinite(v).all() for v in (A,B)):raise ValueError('Ma trận hữu hạn, kích thước 1–12')
                C=a.multiply(A,B);oracle=A@B
                return self.send_json({'actual':C,'oracle':oracle,'error_max':float(np.max(abs(C-oracle))),'pass':bool(np.allclose(C,oracle))})
            self.send_json(run(payload['chapter'],payload['inputs']))
        except ConnectionError:
            self.close_connection=True
        except Exception as ex:
            self.send_json({'error':str(ex)},400)
if __name__=='__main__':
    server = HTTPServer(('127.0.0.1', 8765), Handler)
    print('Open http://127.0.0.1:8765/', flush=True)
    server.serve_forever()
