"""Part 4: unit-level staggered data, covariance estimated in every draw.
T=16 periods, 8 cohorts (adoption 6..13) with n units each, n0 never-treated units shared by all cohorts.
Y_it = unit effect + cohort-by-event-time trend + effect_i*1(post) + AR(1) error (rho=.5). Effects vary across treated units (mean 1).
Errors are scaled by sqrt(n) so the standard error of one cohort coefficient is .16 at every n.
usage: part4.py reps n ratio(n0/n) errors(normal|skewed) design(near|clear) seed"""
import sys, numpy as np; from lib import *
R,n,ratio,err,des,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],int(sys.argv[6])
T,G,P,c=16,8,4,.40; ad=np.arange(6,14); n0=ratio*n; rng=np.random.default_rng(seed)
pre=np.r_[np.zeros(2),np.full(6,.36)] if des=='near' else np.r_[np.zeros(4),np.full(4,1.2)]
A=np.zeros((G,P+1,T))                                  # rows: e=-5..-2 and the average of e=0..3, all minus e=-1
for g,a in enumerate(ad-1):
    for j,e in enumerate(range(-5,-1)): A[g,j,a+e]=1
    A[g,P,a:a+4]=.25; A[g,:,a-1]-=1
post=np.array([np.arange(T)>=a-1 for a in ad]); lev=np.zeros((G,T))
for g,a in enumerate(ad-1): lev[g,a-5:a-1]=pre[g]
CY=.5**abs(np.subtract.outer(np.arange(T),np.arange(T)))
v1=A[0,0]@CY@A[0,0]; sd=.16/np.sqrt(v1*(1/n+1/n0)); het=.5*sd   # error and effect spread
shock=(lambda size: rng.standard_normal(size)) if err=='normal' else (lambda size: rng.standard_exponential(size)-1)
def ar(N):
    u=shock((N,T)); u[:,0]=u[:,0]; 
    for t in range(1,T): u[:,t]=.5*u[:,t-1]+.75**.5*u[:,t]
    return sd*u
A0=A.reshape(G*(P+1),T); idx=np.arange(G*(P+1)).reshape(G,P+1)
Z=np.random.default_rng(7).standard_normal((30000,G)); E=setmat(G)
def build(Yt,Yc):                                      # coefficients and estimated covariance (unit-level clustering)
    m,m0=Yt.shape[1],len(Yc); D=np.einsum('gjt,git->gij',A,Yt); D0=Yc@A0.T; b=D.mean(1)-D0.mean(0).reshape(G,P+1)
    V=np.cov(D0.T)/m0
    for g in range(G): V[np.ix_(idx[g],idx[g])]+=np.cov(D[g].T)/m
    return b,V
KV=A0@(sd**2*CY)@A0.T/n0                               # true covariance
for g in range(G): KV[np.ix_(idx[g],idx[g])]+=(A[g]@(sd**2*CY)@A[g].T)/n; KV[idx[g,P],idx[g,P]]+=het**2/n
kc=maxt_cov(KV[np.ix_(idx[:,P],idx[:,P])],Z,E)
bs,Vs,cs,sp=[],[],[],[]
for r in range(R):
    Yt=ar(G*n).reshape(G,n,T)+lev[:,None]+post[:,None]*(1+het*shock((G,n,1))); Yc=ar(n0)
    b,V=build(Yt,Yc); bs.append(b); Vs.append(V); cs.append(maxt_cov(V[np.ix_(idx[:,P],idx[:,P])],Z,E) if abs(b[:,:P]).max(1).min()<=c else kc)
    h,h0=n//2,n0//2; b1,_=build(Yt[:,:h],Yc[:h0]); b2,V2=build(Yt[:,h:],Yc[h0:]); q=abs(b1[:,:P]).max(1)<=c
    if q.any():
        e=np.zeros((G,P+1)); e[q,P]=1/q.sum(); e=e.ravel(); sp.append((e@b2.ravel(),np.sqrt(e@V2@e)))
B,V=np.array(bs),np.array(Vs); sel=abs(B[:,:,:P]).max(2)<=c; ok=sel.any(1); B,V,cs,sel=B[ok],V[ok],np.array(cs)[ok],sel[ok]; R1=len(B)
w=sel/sel.sum(1,keepdims=True); e=np.zeros((R1,G,P+1)); e[:,:,P]=w; e=e.reshape(R1,-1); x=(w*B[:,:,P]).sum(1)
def out(tag,Se,c5,cb):
    v=(Se*e).sum(1); s=v**.5; k=(Se/v[:,None]).reshape(R1,G,P+1)[:,:,:P]; st,en=truncation(B[:,:,:P],k,x,sel,c)
    cov=lambda l,h: "%.2f,%.4f,%.4f"%row(l,h,1)
    for nm,(l,h) in {'conventional':(x-Z95*s,x+Z95*s),'conditional':invert(x,s,st,en),'simultaneous':(x-c5*s,x+c5*s),'hybrid':invert(x,s,st,en,AL2,cb)}.items():
        print(f"{n},{ratio},{err},{des},{seed},{R1},{tag},{nm},{cov(l,h)}",flush=True)
out('estimated',np.einsum('rij,rj->ri',V,e),cs[:,0],cs[:,1]); out('known',e@KV,kc[0],kc[1])
y,sy=np.array(sp).T; print(f"{n},{ratio},{err},{des},{seed},{len(y)},estimated,split,"+"%.2f,%.4f,%.4f"%row(y-Z95*sy,y+Z95*sy,1))
if seed==1:                                            # is the true covariance right?
    D=np.array(bs).reshape(R,-1); print('#check sd ratio (simulated/true)',np.round(np.mean(D.std(0)/np.sqrt(np.diag(KV))),3),'mean error',np.round(abs(D.mean(0)-np.c_[np.repeat(pre[:,None],P,1),np.ones(G)].ravel()).max(),4),'cond ok',len(y))
