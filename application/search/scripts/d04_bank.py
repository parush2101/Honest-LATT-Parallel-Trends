from common import *
d=pd.read_csv(R6+'fdic/banks.csv',low_memory=False); d['y']=d.REPDTE//10000; d['S']=(pd.to_numeric(d.SUBCHAPS,errors='coerce')==1).astype(int)
d=d[d.y>=1992]; S=d.pivot(index='CERT',columns='y',values='S'); st=d.groupby('CERT').STALP.first()
f=S.eq(1).idxmax(axis=1); ever=S.eq(1).any(axis=1); start=S.notna().idxmax(axis=1); rev=pd.Series([(S.loc[c,f[c]:]==0).any() if ever[c] else False for c in S.index],S.index)
g=pd.Series(0,S.index); g[ever]=f[ever]; g=g[~rev&~(ever&(f==start))]; print(g[g>0].value_counts().sort_index().to_dict())
V={'log assets':log100(d.assign(v=d.ASSET).pivot(index='CERT',columns='y',values='v')),'log loans':log100(d.assign(v=d.LNLSNET).pivot(index='CERT',columns='y',values='v')),'log equity':log100(d.assign(v=d.EQ).pivot(index='CERT',columns='y',values='v')),
 'equity/assets bp':d.assign(v=1e4*d.EQ/d.ASSET).pivot(index='CERT',columns='y',values='v'),'pretax ROA bp':d.assign(v=100*d.ROAPTX).pivot(index='CERT',columns='y',values='v'),'log employees':log100(d.assign(v=d.NUMEMP).pivot(index='CERT',columns='y',values='v'))}
small=d.groupby('CERT').ASSET.median()<1e6
for k,W in V.items():
    W=W.loc[W.index.isin(g.index)&small.reindex(W.index).values]; 
    if 'bp' in k: W=W.clip(*W.stack().quantile([.005,.995]).values)
    cs=(3,5,10,15) if 'bp' in k else (1,2,3,5)
    for lab,kw in (('vs all C banks',{}),('vs C banks in state',dict(strata=st))): screen(es(W,g,st,range(1997,2015),(-5,-4,-3,-2),(0,1,2,3,4),minn=20,**kw),cs,f'S-corp conversion, {k}, {lab}',full=bool(kw))
