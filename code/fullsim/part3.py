"""Part 3: how many cohorts sit near the cutoff. 8 independent cohorts, Sigma known, M=0, true effect 1."""
import sys, numpy as np; from lib import *
R=int(sys.argv[1]); G,P,c,sg=8,4,.40,.16; c5,cb=maxt_iid(G)
print('rho,near,flat,dropped,empty,method,coverage,median,p90')
for rho in (.5,.85):
  Sg=sg**2*rho**abs(np.subtract.outer(np.arange(5),np.arange(5))); L=np.linalg.cholesky(Sg); k=Sg[:P,P]/sg**2
  for near in (0,2,4,6,8):
    rng=np.random.default_rng(100+near); flat=(G-near)//2 ; d=np.r_[np.zeros(flat),np.full(near,.36),np.full(G-near-flat,1.2)]
    mu=np.zeros((G,5)); mu[:,:P]=d[:,None]; mu[:,P]=1
    dr=lambda f: mu+f*rng.standard_normal((R,G,5))@L.T
    B=dr(1); S=abs(B[:,:,:P]).max(2)<=c; ok=S.any(1); B,S=B[ok],S[ok]; n=S.sum(1); x=(B[:,:,P]*S).sum(1)/n; s=sg/np.sqrt(n)
    # cohorts are independent, so dropped ones place no restriction on x
    res=B[:,:,:P]-k*x[:,None,None]; a=np.where(S[:,:,None],(-c-res)/k,-np.inf).max((1,2)); b=np.where(S[:,:,None],(c-res)/k,np.inf).min((1,2))
    B1,B2=dr(2**.5),dr(2**.5); q=abs(B1[:,:,:P]).max(2)<=c; w=q.any(1); m=q[w].sum(1); y=(B2[w][:,:,P]*q[w]).sum(1)/m; h=Z95*sg*2**.5/np.sqrt(m)
    for nm,(l,u) in {'conventional':(x-Z95*s,x+Z95*s),'conditional':invert(x,s,a,b),'simultaneous':(x-c5*s,x+c5*s),'hybrid':invert(x,s,a,b,AL2,cb),'split':(y-h,y+h)}.items():
        print(f"{rho},{near},{flat},{G-near-flat},{100*(1-ok.mean()):.2f},{nm},"+'%.2f,%.4f,%.4f'%row(l,u,1),flush=True)
