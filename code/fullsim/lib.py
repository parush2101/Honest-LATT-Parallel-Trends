"""Intervals used in all four parts. Errors levels: alpha = 5%, hybrid share beta = 0.5%."""
import numpy as np, itertools
from scipy.special import log_ndtr
from scipy.stats import norm
from scipy.optimize import brentq
AL,BE=.05,.005; AL2=(AL-BE)/(1-BE); Z95=norm.ppf(.975)
def ld(a,b):
    """log(Phi(b)-Phi(a)), -inf where b<=a"""
    ok=b>a; a,b=np.where(ok,a,0.),np.where(ok,b,1.)
    f=a>0; a,b=np.where(f,-b,a),np.where(f,-a,b); A,B=log_ndtr(a),log_ndtr(b)
    return np.where(ok,B+np.log1p(-np.exp(np.minimum(A-B,-1e-300))),-np.inf)
def lse(v):
    m=v.max(1); m0=np.where(np.isfinite(m),m,0.); 
    with np.errstate(divide='ignore'): return m0+np.log(np.exp(v-m0[:,None]).sum(1))
def pieces(A,B,lo,hi):
    """[A,B] minus the union of (lo,hi). A,B: (R,), lo,hi: (R,J), lo>=hi means nothing excluded.
    Returns piece ends (R,J+1), empty pieces have end<=start"""
    none=hi<=lo; lo,hi=np.where(none,np.inf,lo),np.where(none,np.inf,hi)
    o=np.argsort(lo,1); lo=np.take_along_axis(lo,o,1); hi=np.take_along_axis(hi,o,1)
    # padded entries sort last; their hi=inf only closes pieces after the final one
    st=np.maximum(A[:,None],np.c_[np.full(len(A),-np.inf),np.maximum.accumulate(np.where(np.isinf(lo),-np.inf,hi),1)])
    en=np.minimum(B[:,None],np.c_[lo,np.full(len(A),np.inf)])
    # after the first padded entry, later pieces duplicate the last one: blank them
    dup=np.c_[np.zeros(len(A),bool),np.isinf(lo)]; return st,np.where(dup,-np.inf,en)
def invert(x,s,st,en,al=AL,cb=None):
    """equal-tailed interval for mu when x~N(mu,s^2) is truncated to the pieces (and to mu+-cb*s if cb given)"""
    if st.ndim==1: st,en=st[:,None],en[:,None]
    X,S=x[:,None],s[:,None]
    def F(mu):
        M=mu[:,None]; l,u=st,en
        if cb is not None: w=(cb*s)[:,None]; l,u=np.maximum(l,M-w),np.minimum(u,M+w)
        return np.exp(np.minimum(lse(ld((l-M)/S,(np.minimum(u,X)-M)/S))-lse(ld((l-M)/S,(u-M)/S)),0))
    r=[]; w=200. if cb is None else cb
    for p in (1-al/2,al/2):
        lo,hi=x-w*s,x+w*s
        for _ in range(55):
            m=(lo+hi)/2; v=F(m)>p; lo=np.where(v,m,lo); hi=np.where(v,hi,m)
        r.append((lo+hi)/2)
    return r
def truncation(pre,k,x,sel,c):
    """pre (R,G,P), k=cov(pre,x)/var(x) (R,G,P). Set of x values giving the same selected cohorts."""
    res=pre-k*x[:,None,None]; kk=np.where(abs(k)<1e-9,1e-9,k)
    e1,e2=(-c-res)/kk,(c-res)/kk; lo,hi=np.minimum(e1,e2).max(2),np.maximum(e1,e2).min(2)   # where cohort g passes
    A=np.where(sel,lo,-np.inf).max(1); B=np.where(sel,hi,np.inf).min(1)
    return pieces(A,B,np.where(sel,1.,lo),np.where(sel,0.,hi))
def maxt_iid(G,n=1000000,seed=99):
    Z=np.sort(np.random.default_rng(seed).standard_normal((n,G)),1); k=np.sqrt(np.arange(1,G+1))
    m=np.maximum((Z[:,::-1].cumsum(1)/k).max(1),(-Z.cumsum(1)/k).max(1)); return np.quantile(m,[1-AL,1-BE])
def setmat(G): return np.array([[g in S for g in range(G)] for r in range(1,G+1) for S in itertools.combinations(range(G),r)],float)
def maxt_cov(V,Z,E):
    """critical values over every cohort set (rows of E) for covariance V of cohort effects"""
    sd=np.sqrt(np.einsum('si,ij,sj->s',E,V,E)); return np.quantile(abs((Z@np.linalg.cholesky(V).T)@(E/sd[:,None]).T).max(1),[1-AL,1-BE])
def cvf(t): return brentq(lambda q: norm.cdf(q-t)-norm.cdf(-q-t)-.95,0,t+9)
def row(lo,hi,t,ok=None):
    ok=np.ones(len(lo),bool) if ok is None else ok; l=(hi-lo)[ok]
    return 100*np.mean(((lo<=t)&(t<=hi))[ok]),np.median(l),np.percentile(l,90)
