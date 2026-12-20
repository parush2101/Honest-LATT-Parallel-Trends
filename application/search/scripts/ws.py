from common import *
from d19_leads import show
from pr import pr
from quick import placebo
T=lambda x:x[:2]
f=pd.read_pickle(R6+'edu/fin.pkl'); f['leaid']=f.leaid.str.zfill(7); f=f[f.year>=1994].drop_duplicates(['leaid','year']); en=f.enrollment_fall_responsible.where(f.enrollment_fall_responsible>=100).astype(float)
Y={}
for v,nm in (('rev_local_total','local revenue'),('rev_local_prop_tax','property tax'),('rev_total','total revenue'),('outlay_capital_total','capital outlay')): Y[nm]=f.assign(z=100*np.log(f[v].where(f[v]>0).astype(float)/en)).pivot(index='leaid',columns='year',values='z')
Y['enrollment']=f.assign(z=100*np.log(en)).pivot(index='leaid',columns='year',values='z')
m=pd.read_pickle(R6+'sd/map.pkl'); 
def timing(kind='wind',mw=1):
    q=m[m.kind==kind]; q=q.groupby(['leaid','year']).mw.sum().unstack(fill_value=0).sort_index(axis=1).cumsum(axis=1); on=q>=mw; g=pd.Series(0,Y['local revenue'].index); anyt=g.index.intersection(q.index); g[anyt]=-1; e=on.index[on.any(axis=1)]; t=on.idxmax(axis=1); e=g.index.intersection(e); g[e]=t[e]; return g
st=pd.Series(Y['local revenue'].index.str[:2],Y['local revenue'].index); cell=pd.Series(st.index,st.index); A=dict(PRE=(-5,-4,-3,-2),POST=(0,1,2,3,4))
def run(g,k,lab,G=range(2000,2017),cs=(3,5,7),minc=10,keep=None,nyt=False,pl=0,**kw):
    W=Y[k]; i=g.index[(g!=-1)&((g>0) if nyt else True)]; i=i if keep is None else i[[keep(x) for x in i]]; a=dict(A,**kw)
    r=es_cell(W.loc[i],g.loc[i],cell.loc[i],G,outer=st.loc[i],minc=minc,top=T,nyt=nyt,**a)
    if r is None: print(lab,k,'too few'); return None
    show(r,f'{lab}: {k}',cs)
    if pl: pr(f'{lab}: {k}',placebo(W.loc[i],g.loc[i],cell.loc[i],st.loc[i],G,top=T,minc=minc,draws=pl,cgrid=cs,**a))
    return r
