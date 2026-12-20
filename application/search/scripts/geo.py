from common import *
from scipy.spatial import cKDTree
W0=pd.read_pickle(R6+'hpi/W.pkl'); L0=pd.read_pickle(R6+'hpi/L.pkl').astype(float)
def xyz(la,lo): la,lo=np.radians(np.asarray(la,float)),np.radians(np.asarray(lo,float)); return 6371*np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]
T0=xyz(L0.INTPTLAT,L0.INTPTLONG)
def expose(la,lo,yr,R,R2):
    "first event year within R km (0 = none within R2, -1 = ring between, dropped)"
    yr=np.asarray(yr).astype(int); t=cKDTree(xyz(la,lo)); a=t.query_ball_point(T0,R); b=t.query_ball_point(T0,R2)
    return pd.Series([yr[i].min() if len(i) else (-1 if len(j) else 0) for i,j in zip(a,b)],W0.index)
def house(g,lab,G,R='',pre=(-5,-4,-3,-2),post=(0,1,2,3,4),cs=(1,2,3,5),minn=20,st='county',**k):
    c=pd.Series(W0.index.str[:5],W0.index); has=c.isin(c[g>0].unique()); i=has&(g!=-1)
    if st=='county': return screen(es(W0[i],g,c,G,pre,post,strata=c,minn=minn,**k),cs,f'{lab}, tract HPI within county')
    s=pd.Series(W0.index.str[:2],W0.index); return screen(es(W0[i],g,s,G,pre,post,strata=s,minn=minn,**k),cs,f'{lab}, tract HPI within state')
def cellhouse(g,lab,G,pre=(-5,-4,-3,-2),post=(0,1,2,3,4),cs=(1,2,3,5),minc=10,outer=None,cbsa=None,top=None):
    c=pd.Series(W0.index.str[:5],W0.index); i=g!=-1; o=None if outer is None else pd.Series(W0.index.str[:2],W0.index)
    return screen(es_cell(W0[i],g,c,G,pre,post,outer=o,minc=minc,top=top),cs,f'{lab}, county cells'+(', state controls' if outer else ', within county')+(' STATE CLUSTERS' if top else ''))
