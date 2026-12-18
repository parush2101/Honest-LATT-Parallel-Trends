"""Does the hybrid's split of the 5% error (beta) drive its performance? usage: beta_check.py reps"""
import sys,os,io,contextlib,numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'alternatives.py')).read().split("table1(.16,np.r_[np.zeros(2)")[0]
exec(src)
bs=(.0005,.001,.005,.01,.025,.04)
def go(lab,d,rho,sg=.16,c=.4,P=4):
    G=len(d); Sg=sg**2*rho**abs(np.subtract.outer(np.arange(P+1),np.arange(P+1))); L=np.linalg.cholesky(Sg); mu=np.zeros((G,P+1)); mu[:,:P]=d[:,None]; mu[:,P]=1
    q=maxt_iid(G); B=mu+rng.standard_normal((R,G,P+1))@L.T; sel=abs(B[:,:,:P]).max(2)<=c; B,sel=B[sel.any(1)],sel[sel.any(1)]; n=sel.sum(1); x=(B[:,:,P]*sel).sum(1)/n; s=sg/np.sqrt(n)
    k=Sg[:P,P]/sg**2; res=B[:,:,:P]-k*x[:,None,None]; a=np.where(sel[:,:,None],(-c-res)/k,-np.inf).max((1,2)); b=np.where(sel[:,:,None],(c-res)/k,np.inf).min((1,2))
    out=[]
    for be in (None,)+bs:
        cb=None if be is None else np.quantile(q,1-be); l,h=inv(x,s,a,b,al if be is None else (al-be)/(1-be),cb)
        out.append(f"{100*np.mean((l<=1)&(1<=h)):.1f}/{np.median(h-l):.3f}/{np.percentile(h-l,90):.2f}")
    print(f"{lab:34}"+'  '.join(f'{o:>15}' for o in out))
print("cells: coverage / median length / 90th pct length\n"+' '*34+'  '.join(f'{o:>15}' for o in ['current']+[f'beta={100*b:g}%' for b in bs]))
z0=np.zeros
go('6 of 8 near cutoff, rho .85',np.r_[z0(2),np.full(6,.36)],.85)
go('6 of 8 near cutoff, rho .5',np.r_[z0(2),np.full(6,.36)],.5)
go('all 8 near cutoff, rho .85',np.full(8,.38),.85)
go('2 of 8 near cutoff, rho .85',np.r_[z0(3),np.full(2,.36),np.full(3,1.2)],.85)
go('none near cutoff, rho .85',np.r_[z0(4),np.full(4,1.2)],.85)
go('3 cohorts, 2 near, rho .85',np.r_[0,.36,.36],.85)
