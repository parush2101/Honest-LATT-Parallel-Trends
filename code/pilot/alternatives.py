"""Full-data alternatives to sample splitting for inference after choosing cohorts (M = 0 part only).
simultaneous: critical value = quantile of max |t_S| over every cohort set (Berk et al. 2013)
hybrid: conditional inference inside a simultaneous interval at level beta (Andrews-Kitagawa-McCloskey 2024)
usage: alternatives.py reps shale_cache.npz"""
import sys, numpy as np, itertools
from scipy.special import log_ndtr
R=int(sys.argv[1]); rng=np.random.default_rng(3); z=1.959964; al,be=.05,.005; al2=(al-be)/(1-be)
def ld(a,b):
    f=a>0; a,b=np.where(f,-b,a),np.where(f,-a,b); A,B=log_ndtr(a),log_ndtr(b); return B+np.log1p(-np.exp(np.minimum(A-B,-1e-300)))
def inv(x,s,a,b,al,cb=None):
    def F(mu):
        l,u=(a,b) if cb is None else (np.maximum(a,mu-cb*s),np.minimum(b,mu+cb*s))
        l,u=np.minimum(l,x),np.maximum(u,x)
        return np.exp(np.where(x>l,ld((l-mu)/s,(x-mu)/s),-np.inf)-ld((l-mu)/s,(u-mu)/s))
    r=[]; w=200 if cb is None else cb
    for p in (1-al/2,al/2):
        lo,hi=x-w*s,x+w*s
        for _ in range(60):
            m=(lo+hi)/2; v=F(m)>p; lo=np.where(v,m,lo); hi=np.where(v,hi,m)
        r.append((lo+hi)/2)
    return r
def maxt_iid(G,n=400000):
    Z=np.sort(rng.standard_normal((n,G)),1); k=np.sqrt(np.arange(1,G+1))
    return np.maximum((Z[:,::-1].cumsum(1)/k).max(1),(-Z.cumsum(1)/k).max(1))
def show(nm,lo,hi,t): print(f"   {nm:26} coverage {100*np.mean((lo<=t)&(t<=hi)):5.1f}  median {np.median(hi-lo):.3f}  p90 {np.percentile(hi-lo,90):.3f}")
def table1(sg,d,lab,c=.40,rho=.85,P=4):
    G=len(d); Sg=sg**2*rho**abs(np.subtract.outer(np.arange(P+1),np.arange(P+1))); L=np.linalg.cholesky(Sg); mu=np.zeros((G,P+1)); mu[:,:P]=d[:,None]; mu[:,P]=1
    q=maxt_iid(G); c5,cb=np.quantile(q,[1-al,1-be]); dr=lambda f: mu+f*rng.standard_normal((R,G,P+1))@L.T
    B=dr(1); sel=abs(B[:,:,:P]).max(2)<=c; B,sel=B[sel.any(1)],sel[sel.any(1)]; n=sel.sum(1); x=(B[:,:,P]*sel).sum(1)/n; s=sg/np.sqrt(n)
    k=Sg[:P,P]/sg**2; res=B[:,:,:P]-k*x[:,None,None]
    a=np.where(sel[:,:,None],(-c-res)/k,-np.inf).max((1,2)); b=np.where(sel[:,:,None],(c-res)/k,np.inf).min((1,2))
    print(f"{lab}: simultaneous critical value {c5:.2f} (beta level {cb:.2f})")
    show('conventional',x-z*s,x+z*s,1); show('ours (conditional)',*inv(x,s,a,b,al),1); show('simultaneous',x-c5*s,x+c5*s,1); show('hybrid',*inv(x,s,a,b,al2,cb),1)
    B1,B2=dr(2**.5),dr(2**.5); q1=abs(B1[:,:,:P]).max(2)<=c; w=q1.any(1); n=q1[w].sum(1); x=(B2[w][:,:,P]*q1[w]).sum(1)/n; h=z*sg*2**.5/np.sqrt(n); show('sample splitting',x-h,x+h,1)
table1(.16,np.r_[np.zeros(2),np.full(6,.36)],'Table 1 design (cohorts near the cutoff)')
table1(.16,np.r_[np.zeros(4),np.full(4,1.2)],'Clear-cut design (none near the cutoff)')
f=np.load(sys.argv[2]); b,Sig,N,P,G,K=[f[k] for k in('bhat','Sigma','sizes','npre','G','K')]; P,G,K=int(P),int(G),int(K); c=.03
def eta(S):
    v=np.zeros(G*K)
    for g in S: v[g*K+P:(g+1)*K]=N[g]/N[list(S)].sum()/(K-P)
    return v
sets=[S for r in range(1,G+1) for S in itertools.combinations(range(G),r)]; E=np.array([eta(S) for S in sets]); C=E@Sig@E.T; sd=np.sqrt(np.diag(C))
w,U=np.linalg.eigh(Sig); Z=rng.standard_normal((60000,G*K))*np.sqrt(np.maximum(w,0)); mx=np.concatenate([abs(Zc@U.T@E.T/sd).max(1) for Zc in np.array_split(Z,12)]); c5,cb=np.quantile(mx,[1-al,1-be])
X=b.reshape(G,K)[:,:P]; S=np.where(abs(X).max(1)<=c)[0]; e=eta(S); x=e@b; s=(e@Sig@e)**.5; k=(Sig@e/s**2).reshape(G,K)[S][:,:P]; res=X[S]-k*x
a=np.minimum((-c-res)/k,(c-res)/k).max(); bb=np.maximum((-c-res)/k,(c-res)/k).min()
print(f"Shale (log points, before and after adding M=3), critical value {c5:.2f}")
for nm,(l,h) in {'conventional':(x-z*s,x+z*s),'ours (conditional)':inv(x,s,a,bb,al),'simultaneous':(x-c5*s,x+c5*s),'hybrid':inv(x,s,a,bb,al2,cb)}.items(): print(f"   {nm:20} [{100*l:.1f}, {100*h:.1f}]   [{100*l-3:.1f}, {100*h+3:.1f}]")
