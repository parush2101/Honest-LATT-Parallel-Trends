from geo import *
from quick import placebo,es_cell,hybrid
from d19_leads import show
from pr import pr
import sch
c=pd.Series(W0.index.str[:5],W0.index); s=pd.Series(W0.index.str[:2],W0.index); T=lambda x:x[:2]; PRE,POST=(-5,-4,-3,-2),(0,1,2,3,4); GG=range(2001,2019)
S=sch.geo.join(sch.first.rename('f')).join(sch.chm).join(sch.E.groupby('ncessch').enrollment.max().rename('mx')); e=S[(S.charter!=1)&(S.f>=1999)&(S.mx>=250)]; R=3; g=expose(e.la,e.lo,e.f,R,2*R); i=(g!=-1).values; W,g,c,s=W0[i],g[i],c[i],s[i]
pr('New school>=250 3km',placebo(W,g,c,s,GG,PRE,POST,top=T,draws=200,cgrid=(1,1.5,2)))
for nm,G in (('cohorts 2001-2003',range(2001,2004)),('no 2004-2009 cohorts',[y for y in GG if not 2004<=y<=2009]),('2010-2018',range(2010,2019)),('2001-2009',range(2001,2010))):
    r=es_cell(W,g,c,G,PRE,POST,outer=s,minc=10,top=T); show(r,nm,(1,1.5,2)) if r else print(nm,'none')
# longer post path for kept cohorts and placebo distribution of LATT and gap: random never-treated cells in the same state with the same dates
W=W.sort_index(axis=1); rng=np.random.default_rng(11); TR={};NV={}; o_of=s.groupby(c).first(); ev=list(PRE)+list(POST)
for k in GG:
    X=pd.DataFrame((W[[k+x for x in ev]].values-W[[k-1]].values).astype(float),W.index); X=X[X.notna().all(axis=1)]; gi=g.loc[X.index]; n=gi==0; q=X[n].groupby(s.loc[X.index][n]); m=q.size(); C0=q.mean()[m>=3]
    f=lambda M: (lambda D:(D[o_of.reindex(D.index).isin(C0.index)]).pipe(lambda D:D-C0.loc[o_of[D.index]].values))(X[M].groupby(c.loc[X.index][M]).mean()); TR[k]=f(gi==k); NV[k]=f(n)
def est(D):
    w=np.array([len(D[k]) for k in GG]); b=np.array([D[k].values.mean(0) for k in GG]); mp=abs(b[:,:4]).max(1); th=b[:,4:].mean(1); A=w@th/w.sum(); o=[A]
    for cc in (1,1.5,2):
        u=mp<=cc; l=(w[u]@th[u])/w[u].sum() if u.any() else np.nan; o+=[l,A-l]
    return o
act=est(TR); P=[]
pool={k:{o:NV[k].index[o_of[NV[k].index].values==o].values for o in o_of[NV[k].index].unique()} for k in GG}
for _ in range(500):
    D={}
    for k in GG:
        idx=[]
        for o,n in o_of[TR[k].index].value_counts().items():
            q=pool[k].get(o,[]); 
            if len(q): idx+=list(rng.choice(q,n,replace=n>len(q)))
        D[k]=NV[k].loc[idx]
    P.append(est(D))
P=np.array(P); lab=['ATT','LATT1','gap1','LATT1.5','gap1.5','LATT2','gap2']
for j,l in enumerate(lab): v=P[:,j]; v=v[~np.isnan(v)]; print(f'{l}: actual {act[j]:+.2f}, placebo mean {v.mean():+.2f} sd {v.std():.2f}, two-sided p {np.mean(abs(v-v.mean())>=abs(act[j]-v.mean())):.3f}')
