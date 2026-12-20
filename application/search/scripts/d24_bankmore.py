from common import *
d=pd.read_csv(R6+'fdic/banks.csv',low_memory=False); d['y']=d.REPDTE//10000; print(d.HCTMULT.value_counts(dropna=False).to_dict(),d.BKCLASS.value_counts().to_dict()); st=d.groupby('CERT').STALP.first(); sz=pd.cut(d.groupby('CERT').ASSET.first(),[0,5e4,1.5e5,5e5,1e12]).astype(str); P=lambda v:d.pivot(index='CERT',columns='y',values=v)
O={'assets':log100(P('ASSET')),'loans':log100(P('LNLSNET')),'employees':log100(P('NUMEMP'))}
def on(S,tol=.0):
    g=pd.Series(-1,S.index); 
    for u,v in zip(S.index,S.values):
        v_=v[~np.isnan(v)]; 
        if len(v_)<10: continue
        y=S.columns[~np.isnan(v)]
        if v_.max()==0: g[u]=0
        elif v_[0]==0 and v_[v_.argmax():].mean()>=1-tol: g[u]=y[v_.argmax()]
    return g
H=P('HCTMULT'); K=P('BKCLASS'); ASS=P('ASSET').notna()
D={'Joins holding company':on(H.isin(['ONE','MULT','YES']).astype(float).where(ASS)),'Joins multi-bank holding company':on(H.eq('MULT').astype(float).where(ASS),.2),'National to state charter':None}
N=K.eq('N').astype(float).where(ASS); g=on(1-N); D['National to state charter']=g
for nm,g in D.items():
    print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum())
    for k,W in O.items():
        for l,s in (('state',st),('size',sz)): screen(es(W[(g!=-1).reindex(W.index).values],g,st,range(1996,2018),(-5,-4,-3,-2),(0,1,2,3,4),strata=s,minn=15),(2,3,5,7),f'{nm}, log {k}, {l} strata')
