from common import *
D=pd.read_pickle(R6+'edu/coll.pkl'); D=D[D.year>=1984]; P=lambda v:D.pivot(index='unitid',columns='year',values=v)
mode=lambda v:D.dropna(subset=[v]).groupby('unitid')[v].agg(lambda x:x.mode().iloc[0])
st=mode('state_abbr'); ct=mode('inst_control'); lev=mode('institution_level')
Y={'total enrollment':log100(P('L99')),'undergraduates':log100(P('L1'))}; N=P('inst_name').ffill(axis=1,limit=3)
def onset(S,y0=1986,tol=0):
    S=S.loc[:,y0:].ffill(axis=1); g=pd.Series(-1,S.index); on=S.eq(1); ev=on.any(axis=1)&S.notna().any(axis=1); g[~ev&(S.notna().sum(axis=1)>=15)]=0; t=on.idxmax(axis=1)
    for u in S.index[ev]:
        r=S.loc[u].dropna()
        if r.iloc[0]==0 and (r.loc[t[u]:]==1).mean()>=1-tol: g[u]=t[u]
    return g
def has(p): return N.apply(lambda c:c.astype(str).str.contains(p,case=False,regex=True)).astype(float).where(N.notna())
U=has(r'\bUNIV'); C=has(r'\bCOLL|\bINST|\bC\b|SEMINARY|SCHOOL'); gU=onset(U,tol=.05); gU[(gU>0)&~(C.max(axis=1)==1)]=-1
h=P('offering_highest_level'); h=h.where((h>0)&(h<=9)); gM=onset(h.ge(7).astype(float).where(h.notna()),1987,tol=.1); gD=onset(h.ge(9).astype(float).where(h.notna()),1987,tol=.1); gB=onset(h.ge(5).astype(float).where(h.notna()),1987,tol=.1)
ct=ct.reindex(lev.index); four=lev.index[(lev==4)&ct.isin([1,2])] if (lev==4).any() else lev.index[ct.isin([1,2])]; np4=four; pubs=lev.index[ct==1]
