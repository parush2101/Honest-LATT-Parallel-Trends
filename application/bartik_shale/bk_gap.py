"""Selection-adjusted interval for the gap between the pooled estimate and the LATT: Theorem 1 applied to the contrast w - lambda(S).
q_gamma is taken over the gaps of all proper cohort sets. Also simulates coverage with the estimates plugged in as the truth."""
from bk_ctrl import *
import json,lib
def crit(W,Vt,Z,be=lib.BE):
    sd=np.sqrt(np.maximum(np.einsum('si,ij,sj->s',W,Vt,W),0)); W=W[sd>1e-9]/sd[sd>1e-9,None]; m=np.zeros(len(Z))
    for q in np.array_split(np.arange(len(W)),8): m=np.maximum(m,abs(Z@W[q].T).max(1))
    return np.quantile(m,1-be)
def gap(r,cs,drop=(),sim=0):
    k=[j for j,y in enumerate(r['G']) if y not in drop]; b,U,nn,p=r['b'][k],r['U'][:,k],r['nn'][k].astype(float),r['p']; n=len(nn); Ut=U[:,:,p:].mean(2); Vt=Ut.T@Ut; w=nn/nn.sum()
    E=lib.setmat(n)*nn; E/=E.sum(1,keepdims=True); q=crit(w-E,Vt,np.random.default_rng(1).standard_normal((40000,n))@np.linalg.cholesky(Vt).T); out={}
    def one(b,c):
        s=abs(b[:,:p]).max(1)<=c
        if not s.any() or s.all(): return None
        e=w-np.where(s,nn,0)/nn[s].sum(); x=e@b[:,p:].mean(1); se=np.sqrt(e@Vt@e); A,B=lib.truncation(b[None,:,:p],(np.einsum('sge,s->ge',U[:,:,:p],Ut@e)/se**2)[None],np.array([x]),s[None],c)
        l,h=lib.invert(np.array([x]),np.array([se]),A,B,lib.AL2,q); return x,se,l[0],h[0],e
    for c in cs:
        z=one(b,c)
        if z is None: continue
        o=dict(gap=z[0],se=z[1],conv=(z[0]-1.96*z[1],z[0]+1.96*z[1]),adj=(z[2],z[3]))
        if sim:
            D=(np.random.default_rng(7).standard_normal((sim,len(U)))@U.reshape(len(U),-1)).reshape(sim,*b.shape); t=b[:,p:].mean(1); R=[(y[2]<=y[4]@t<=y[3],abs(y[0]-y[4]@t)<=1.96*y[1]) for y in (one(b+d,c) for d in D) if y is not None]; o['coverage_adj_conv']=np.mean(R,0).tolist()
        out[c]=o
    return out
if __name__=='__main__':
    ps=play+'_'+pd.Series(play.index.str[:2],play.index); T=(1,1.5,2,3,4,5,7); res={}
    for k,out,lab,dr,cs in (('population',play,'main',(),T),('population',play,'no 2010',(2010,),(3,)),('population',play,'no 2007',(2007,),(3,)),('population',ps,'play x state',(),(3,)),('authors population',play,'alt series',(),(3,)),('county HPI',play,'HPI',(),(3,))):
        res[lab]=gap(full(k,out)[1],cs,dr,sim=2500 if lab=='main' else 0)
        for c,o in res[lab].items(): print(lab,c,'%.2f (%.2f)'%(o['gap'],o['se']),'conv',np.round(o['conv'],2),'adj',np.round(o['adj'],2),o.get('coverage_adj_conv',''))
    json.dump(res,open(R6+'../../honest-latt-sim/application/bartik_shale/gap_intervals.json','w'),indent=1,default=float)
