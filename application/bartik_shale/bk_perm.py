"""Randomization check: treated status is reshuffled among the counties of each play, keeping the number treated. Full covariance."""
from bk_ctrl import *
from scipy.stats import chi2
import sys
B=int(sys.argv[1]); p=4
for k in ('population','county HPI'):
    i=g.index[g!=-1].intersection(O[k].index); W=O[k].loc[i]; ev=list(PRE)+list(POST); C=[]
    for y in full(k)[0]['G']:
        X=pd.DataFrame(W[[y+e for e in ev]].values-W[[y-1]].values,index=i).astype(float).dropna(); L=[]
        for q in play[X.index[g[X.index]==y]].unique():
            f=X.index[(play[X.index]==q)&g[X.index].isin([0,y])]; t=(g[f]==y).values
            if (~t).sum()>=3: L.append((X.loc[f].values,t))
        C.append((y,L))
    def stat(sh,rng=None,c=3.):
        b=[];V=[];n=[]
        for y,L in C:
            D=[];Vc=0;N=sum(t.sum() for _,t in L)
            for X,t in L:
                if sh: t=rng.permutation(t)
                Z=X[~t]; D.append(X[t]-Z.mean(0)); Z=Z-Z.mean(0); Vc=Vc+(t.sum()/N)**2*Z.T@Z/(len(Z)*(len(Z)-1))
            D=np.concatenate(D); d=D.mean(0); b.append(d); V.append((D-d).T@(D-d)/(N*(N-1))+Vc); n.append(N)
        b=np.array(b); n=np.array(n,float); w=n/n.sum(); pool=w@b; VP=sum(a*a*v for a,v in zip(w,V)); th=b[:,p:].mean(1); A=w@th; sA=np.sqrt(VP[p:,p:].mean())
        wd=pool[:p]@np.linalg.solve(VP[:p,:p],pool[:p]); mt=(abs(pool[:p])/np.sqrt(np.diag(VP)[:p])).max(); sp=np.sqrt((w[:,None]*(b[:,:p]-pool[:p])**2).sum()/p)
        s=abs(b[:,:p]).max(1)<=c; La=w[s]@th[s]/w[s].sum() if s.any() else np.nan
        return [wd,mt,sp,A,A/sA,La,A-La,s.sum()]
    a=stat(False); rng=np.random.default_rng(11); P=np.array([stat(True,rng) for _ in range(B)])
    pv=lambda j:np.nanmean(abs(P[:,j])>=abs(a[j]))
    print(k,'| Wald %.1f nominal p %.4f, size of 5%% test %.2f, randomization p %.3f | max t %.2f p %.3f | spread %.2f median %.2f p %.4f'%(a[0],1-chi2.cdf(a[0],p),np.mean(P[:,0]>chi2.ppf(.95,p)),pv(0),a[1],pv(1),a[2],np.median(P[:,2]),pv(2)))
    print('   ATT %.2f p %.4f t %.2f, size |t|>1.96 %.3f, sd %.2f | LATT %.2f p %.4f sd %.2f | gap %.2f p %.4f sd %.2f | kept actual %d median %d'%(a[3],pv(3),a[4],np.mean(abs(P[:,4])>1.96),P[:,3].std(),a[5],pv(5),np.nanstd(P[:,5]),a[6],pv(6),np.nanstd(P[:,6]),a[7],np.median(P[:,7])))
