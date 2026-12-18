"""Checks: union-of-pieces truncation against brute force, and exact coverage with correlated cohorts."""
import numpy as np; from scipy.stats import norm; from lib import *
rng=np.random.default_rng(1); G,P,c=8,4,.4
# random correlated design: shared controls (equicorrelated part) + AR(1) within cohort
C=.16**2*.85**abs(np.subtract.outer(np.arange(5),np.arange(5))); Sig=np.kron(np.eye(G)*.6+.4,C); L=np.linalg.cholesky(Sig)
mu=np.zeros((G,5)); mu[2:,:4]=.36; mu[:,4]=1; R=20000
B=(mu.ravel()+rng.standard_normal((R,G*5))@L.T).reshape(R,G,5); sel=abs(B[:,:,:P]).max(2)<=c; B,sel=B[sel.any(1)],sel[sel.any(1)]
R=len(B); w=sel/sel.sum(1,keepdims=True); e=np.zeros((R,G,5)); e[:,:,4]=w; e=e.reshape(R,-1); Se=e@Sig; v=(Se*e).sum(1); s=v**.5; x=(w*B[:,:,4]).sum(1); k=(Se/v[:,None]).reshape(R,G,5)[:,:,:P]
st,en=truncation(B[:,:,:P],k,x,sel,c)
bad=0
for r in range(400):                    # brute force: move x on a grid, recompute selection
    g=x[r]+np.linspace(-6,6,2001)*s[r]; pre=B[r,:,:P]+k[r]*(g-x[r])[:,None,None]
    same=((abs(pre).max(2)<=c)==sel[r]).all(1); inn=((g[:,None]>=st[r])&(g[:,None]<=en[r])).any(1); bad+=(same!=inn).sum()
print('grid mismatches:',bad,'of',400*2001,' mean pieces',(en>st).sum(1).mean(),' more than one piece:',((en>st).sum(1)>1).mean())
Z=rng.standard_normal((200000,G)); c5,cb=maxt_cov(Sig[4::5,4::5],Z,setmat(G))
for nm,(l,h) in {'conventional':(x-Z95*s,x+Z95*s),'conditional':invert(x,s,st,en),'simultaneous':(x-c5*s,x+c5*s),'hybrid':invert(x,s,st,en,AL2,cb)}.items(): print(nm,'%.1f %.3f %.3f'%row(l,h,1))
Z=rng.standard_normal((400000,8)); print('crit iid vs cov:',maxt_iid(8),maxt_cov(np.eye(8),Z,setmat(8)))
