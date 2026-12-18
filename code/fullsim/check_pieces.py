"""Stress test with a generic dense covariance, so dropped cohorts cut holes in the truncation set."""
import numpy as np; from lib import *
rng=np.random.default_rng(2); G,P,c=4,2,.5; q=G*(P+1)
A=rng.standard_normal((q,q)); C=A@A.T+np.eye(q)*.3*q; d=np.sqrt(np.diag(C)); C=C/np.outer(d,d)*.45**2
for g in range(G):                       # strong link between every pre coefficient and the effects
    pass
F=np.r_[[1.,.8,1.]*G]; Sig=.45**2*(.7*np.outer(F,F)+.3*C/.45**2); L=np.linalg.cholesky(Sig); R=40000
mu=np.zeros((G,P+1)); mu[:,:P]=np.array([0,.3,.5,.7])[:,None]; mu[:,P]=1
B=(mu.ravel()+rng.standard_normal((R,q))@L.T).reshape(R,G,P+1); sel=abs(B[:,:,:P]).max(2)<=c; ok=sel.any(1); B,sel=B[ok],sel[ok]; R=len(B)
w=sel/sel.sum(1,keepdims=True); e=np.zeros((R,G,P+1)); e[:,:,P]=w; e=e.reshape(R,-1); Se=e@Sig; v=(Se*e).sum(1); s=v**.5; x=(w*B[:,:,P]).sum(1); k=(Se/v[:,None]).reshape(R,G,P+1)[:,:,:P]
st,en=truncation(B[:,:,:P],k,x,sel,c); np_=(en>st).sum(1); bad=0
for r in range(1500):
    g=x[r]+np.linspace(-6,6,2001)*s[r]; pre=B[r,:,:P]+k[r]*(g-x[r])[:,None,None]; same=((abs(pre).max(2)<=c)==sel[r]).all(1); bad+=(same!=((g[:,None]>st[r])&(g[:,None]<en[r])).any(1)).sum()
print('mismatches',bad,'of',1500*2001,'| share with 1,2,3+ pieces',[(np_==1).mean().round(3),(np_==2).mean().round(3),(np_>2).mean().round(3)])
V=Sig.reshape(G,P+1,G,P+1)[:,P,:,P]; c5,cb=maxt_cov(V,rng.standard_normal((400000,G)),setmat(G))
for nm,(l,h) in {'conventional':(x-Z95*s,x+Z95*s),'conditional':invert(x,s,st,en),'hybrid':invert(x,s,st,en,AL2,cb)}.items():
    print(nm,'all %.1f %.3f %.3f'%row(l,h,1),'| multi-piece draws %.1f'%row(l,h,1,np_>1)[0])
