"""Pilot: cohort pre-trends that cancel in the pooled event study.
12 equal cohorts, true effect 1. 6 flat, 3 trending up, 3 trending down, linear trends from e=-1,
so the pooled pre-trend is exactly zero in population. Coefs ~ N(tau+delta, Sigma), AR(1), Sigma known.
usage: cancel_sim.py reps outdir"""
import sys, numpy as np
from scipy.special import log_ndtr
from scipy.stats import norm, chi2
from scipy.optimize import brentq
R=int(sys.argv[1]); out=sys.argv[2]; Ms=(0,.10,.25)
pre=np.array([-5,-4,-3,-2]); post=np.arange(4); e=np.r_[pre,post]; P=4; G=12; z=norm.ppf(.975); C=.25; slope=.10
cvf=lambda t: brentq(lambda q: norm.cdf(q-t)-norm.cdf(-q-t)-.95,0,t+9)
def logdiff(a,b):                      # log(Phi(b)-Phi(a)), a<b, stable
    f=a>0; a,b=np.where(f,-b,a),np.where(f,-a,b); A,B=log_ndtr(a),log_ndtr(b)
    return B+np.log1p(-np.exp(np.minimum(A-B,-1e-300)))
def tn(x,s,a,b):                       # equal-tailed interval for mu, x~N(mu,s2) on [a,b]
    F=lambda mu: np.exp(logdiff((a-mu)/s,(x-mu)/s)-logdiff((a-mu)/s,(b-mu)/s))
    r=[]
    for p in (.975,.025):
        lo,hi=x-200*s,x+200*s
        for _ in range(70):
            m=(lo+hi)/2; u=F(m)>p; lo=np.where(u,m,lo); hi=np.where(u,hi,m)
        r.append((lo+hi)/2)
    return r
def scen(name):
    d=np.zeros((G,8)); t=slope*(e+1)
    if name!='none':
        d[6:9]=t; d[9:]=-t
    if name in('stops','stops+hidden'): d[9:,P:]=0
    if name=='stops+hidden': d[:6,P:]=.10
    return d
print("coverage/median length for LATT: fixed-set (ignores selection) | ours | sample split, at each M")
for sg in (.03,.10,.15):
  S=sg**2*.5**abs(np.subtract.outer(np.arange(8),np.arange(8))); L=np.linalg.cholesky(S); Si=np.linalg.inv(S[:P,:P]/G)
  l=np.r_[np.zeros(P),np.full(4,.25)]; s1=(l@S@l)**.5; k=(S@l)[:P]/s1**2
  for nm in ('none','persists','stops','stops+hidden'):
    rng=np.random.default_rng(5); d=scen(nm); mu=d+np.r_[np.zeros(P),np.ones(4)]
    B=mu+rng.standard_normal((R,G,8))@L.T; pool=B.mean(1)
    np.savetxt(f'{out}/pool_{sg}_{nm}.csv',pool[:200],delimiter=','); np.savetxt(f'{out}/S_{sg}.csv',S/G,delimiter=',')
    ps=np.einsum('ri,ij,rj->r',pool[:,:P],Si,pool[:,:P])<chi2.ppf(.95,P)
    eff=B@l; V=d@l
    def lat(B,f):
        sel=abs(B[:,:,:P]).max(2)<=C; return sel,sel.sum(1)
    sel,n=lat(B,1); ok=n>0; nn=np.maximum(n,1)
    th=(eff*sel).sum(1)/nn; s=s1/np.sqrt(nn)
    # truncation: x_ge = a*theta + r, a = cov/var = k*s1^2/n / (s1^2/n) = k for kept cohorts; dropped are independent
    x=B[:,:,:P]; res=x-k*th[:,None,None]; 
    lo=np.where(sel[:,:,None],(-C-res)/k,-np.inf).max((1,2)); hi=np.where(sel[:,:,None],(C-res)/k,np.inf).min((1,2))
    a,b=tn(th,s,lo,hi)
    B1=mu+rng.standard_normal((R,G,8))@L.T*2**.5; B2=mu+rng.standard_normal((R,G,8))@L.T*2**.5
    q,m=lat(B1,1); okm=m>0; m=np.maximum(m,1); t2=((B2@l)*q).sum(1)/m; ss=s1*2**.5
    A=eff.mean(1); sa=s1/G**.5
    cov=lambda u,v,w: 100*np.mean(((u<=1)&(1<=v))[w])
    print(f"\nsigma={sg} {nm}: pooled pre-test passes {100*ps.mean():.1f}%  ATT bias {A.mean()-1:+.3f} coverage {cov(A-z*sa,A+z*sa,ok|True):.1f} len {2*z*sa:.3f} | LATT bias {th[ok].mean()-1:+.3f}, trending cohorts kept {sel[:,6:].sum(1).mean():.2f}, flat kept {sel[:,:6].sum(1).mean():.2f}, empty {100*(1-ok.mean()):.1f}%")
    wrong=ok&(sel[:,6:].sum(1)>0)
    for M in Ms:
        h=lambda sd: np.array([cvf(M/(sd/np.sqrt(j)))*sd/np.sqrt(j) for j in range(1,G+1)])
        f=h(s1)[nn-1]; hs=h(ss)[m-1]
        print(f"   M={M:4}: fixed {cov(th-f,th+f,ok):5.1f} {np.median(2*f[ok]):.3f} | ours {cov(a-M,b+M,ok):5.1f} {np.median((b-a+2*M)[ok]):.3f} (p90 {np.percentile((b-a+2*M)[ok],90):.2f}) | split {cov(t2-hs,t2+hs,okm):5.1f} {np.median(2*hs[okm]):.3f} (p90 {np.percentile(2*hs[okm],90):.2f})")
