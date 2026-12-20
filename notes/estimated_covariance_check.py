# Plug-in check: 3 cohorts, 2 pre + 1 post coefficient each. Z~N(0,O), Ohat ~ Wishart(df)/df independent. Thresholds local: a=sqrt(n)(beta-c).
# Scaled so sqrt(n)*(2c)=D. h = distance of the true pre-trend from the cutoff in s.e. Prob of reporting an interval that misses beta_S must be <= .05.
import numpy as np,sys
from scipy.stats import norm
rng=np.random.default_rng(int(sys.argv[1])); al,ga=.05,.005; eta=(al-ga)/(1-ga); G,K=3,2; d=G*(K+1); N=int(sys.argv[3]); rho=float(sys.argv[2])
R=np.full((K+1,K+1),rho)+np.eye(K+1)*(1-rho); O=np.kron(np.eye(G),R)*.8+.2*np.kron(np.ones((G,G)),R); L=np.linalg.cholesky(O)
sets=[[g for g in range(G) if m>>g&1] for m in range(1,2**G)]; lS={tuple(S):sum(np.eye(d)[g*(K+1)+K] for g in S)/len(S) for S in sets}; LM=np.array(list(lS.values())); E0=rng.normal(size=(4000,len(LM)))
def qg(Oh):
    C=LM@Oh@LM.T; s=np.sqrt(np.diag(C)); w,V=np.linalg.eigh(C/np.outer(s,s)); return np.quantile(np.abs(E0@(V*np.sqrt(np.maximum(w,0))).T).max(1),1-ga)
pre=[[g*(K+1)+e for e in range(K)] for g in range(G)]; D=12.
def run(h,df):
    miss=rep=naive=0; m=np.zeros(d)
    for g in range(G): m[pre[g][0]]=D/2+h[g]      # true first pre coef is h above +c; c = D/2
    c=D/2; q0=qg(O)
    for i in range(N):
        Z=L@rng.normal(size=d)
        if df: A=L@rng.normal(size=(d,df)); Oh=A@A.T/df; q=qg(Oh)
        else: Oh,q=O,q0
        b=m+Z; S=tuple(g for g in range(G) if np.abs(b[pre[g]]).max()<=c)
        if not S: continue
        rep+=1; l=lS[S]; s=np.sqrt(l@Oh@l); k=Oh@l/s**2; t=l@Z; naive+=abs(t)>1.96*s
        if abs(t)>q*s: miss+=1; continue
        pts=[-q*s,q*s]
        for g in range(G):
            for j in pre[g]:
                if abs(k[j])>1e-12: pts+=[t+(u-b[j])/k[j] for u in(-c,c)]
        p=np.unique(np.clip(pts,-q*s,q*s)); mid=(p[1:]+p[:-1])/2; ok=np.ones(len(mid),bool)
        for g in range(G):
            kept=np.all([np.abs(b[j]+k[j]*(mid-t))<=c for j in pre[g]],0); ok&=kept if g in S else ~kept
        F=norm.cdf(p/s); ms=np.diff(F)*ok; den=ms.sum(); num=((np.clip(norm.cdf(t/s),F[:-1],F[1:])-F[:-1])*ok).sum(); U=num/den
        miss+=U<eta/2 or U>1-eta/2
    return 100*miss/N,100*naive/N,100*rep/N
for nm,h in (('all on cutoff',(0,0,0)),('0.5 se below',(-.5,)*3),('1 se above',(1,)*3),('one near, two kept',(0,-5,-5)),('mixed',(-1,0,1)),('all 3 se above',(3,)*3)):
    print(f'rho={rho} {nm:20}'+' '.join(f'df={df or "known"}: miss {x[0]:.1f} usual {x[1]:.1f} |' for df in (12,30,100,0) for x in [run(h,df)]),flush=True)
