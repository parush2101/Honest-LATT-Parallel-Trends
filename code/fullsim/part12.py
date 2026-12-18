"""Parts 1-2: cohort trends that cancel in the pooled study. 12 equal cohorts (6 flat, 3 up, 3 down), Sigma known, true effect 1.
Writes pooled draws for the Rambachan-Roth runs. usage: part12.py reps sigma rrdir"""
import sys, os, numpy as np; from scipy.stats import chi2; from lib import *
R=int(sys.argv[1]); sg=float(sys.argv[2]); out=sys.argv[3]; os.makedirs(out,exist_ok=True)
G,P,c,sl=12,4,.25,.10; e=np.r_[-5:-1,0:4]; c5,cb=maxt_iid(G)
S=sg**2*.5**abs(np.subtract.outer(np.arange(8),np.arange(8))); L=np.linalg.cholesky(S); Si=np.linalg.inv(S[:P,:P]/G)
l=np.r_[np.zeros(P),np.full(4,.25)]; s1=(l@S@l)**.5; k=(S@l)[:P]/s1**2; np.savetxt(f'{out}/S_{sg}.csv',S/G,delimiter=',')
def scen(nm):
    d=np.zeros((G,8)); t=sl*(e+1); d[6:9]=t; d[9:]=-t
    if nm!='persists': d[9:,P:]=0
    if nm=='stops+hidden': d[:6,P:]=.10
    return d
print('sigma,scenario,pretest_pass,bias_att,bias_latt,trending_kept,empty,M,method,coverage,median,p90')
for nm in ('persists','stops','stops+hidden'):
    rng=np.random.default_rng(5); mu=scen(nm)+np.r_[np.zeros(P),np.ones(4)]
    dr=lambda f: mu+f*rng.standard_normal((R,G,8))@L.T
    B=dr(1); pool=B.mean(1); np.savetxt(f'{out}/pool_{sg}_{nm}.csv',pool[:1200],delimiter=',')
    ps=100*np.mean(np.einsum('ri,ij,rj->r',pool[:,:P],Si,pool[:,:P])<chi2.ppf(.95,P)); att=pool@l
    q=abs(B[:,:,:P]).max(2)<=c; ok=q.any(1); B,q=B[ok],q[ok]; n=q.sum(1); x=((B@l)*q).sum(1)/n; s=s1/np.sqrt(n)
    res=B[:,:,:P]-k*x[:,None,None]; a=np.where(q[:,:,None],(-c-res)/k,-np.inf).max((1,2)); b=np.where(q[:,:,None],(c-res)/k,np.inf).min((1,2))
    B1,B2=dr(2**.5),dr(2**.5); q1=abs(B1[:,:,:P]).max(2)<=c; w=q1.any(1); m=q1[w].sum(1); y=((B2[w]@l)*q1[w]).sum(1)/m
    hd=f"{sg},{nm},{ps:.1f},{att.mean()-1:.4f},{x.mean()-1:.4f},{q[:,6:].sum(1).mean():.3f},{100*(1-ok.mean()):.2f}"
    pr=lambda M,nn,a,b: print(hd+f",{M},{nn},"+'%.2f,%.4f,%.4f'%row(a,b,1),flush=True)
    h=Z95*s1/G**.5; pr(0,'ATT conventional',att-h,att+h); cl,cu=invert(x,s,a,b); hl,hu=invert(x,s,a,b,AL2,cb)
    for M in (0,.10,.25):
        f=lambda sd,n: np.array([cvf(M/(sd/j**.5))*sd/j**.5 for j in range(1,G+1)])[n-1]
        h=f(s1,n); pr(M,'conventional',x-h,x+h); pr(M,'conditional',cl-M,cu+M); pr(M,'simultaneous',x-c5*s-M,x+c5*s+M); pr(M,'hybrid',hl-M,hu+M); h=f(s1*2**.5,m); pr(M,'split',y-h,y+h)
