from common import *
from d19_leads import show
p=pd.read_pickle(R6+'air/panel.pkl'); p=p[(p.year<=2019)&(p.q>=3)]; c=p.groupby('r').agg(c1=('c1','first'),c2=('c2','first'),mi=('mi','first')); W=log100(p.pivot(index='r',columns='year',values='fare')); dist=pd.cut(c.mi,[0,500,1000,1500,9999]).astype(str)
for k,nm in (('lcc','LCC'),('wn','Southwest')):
    S=(p.pivot(index='r',columns='year',values=k)>=2).astype(int); n=(p.pivot(index='r',columns='year',values=k)>0).astype(int); g=pd.Series(-1,S.index); 
    for r in S.index:
        v=S.loc[r].values; u=n.loc[r].values; y=S.columns
        if v.all(): g[r]=0; continue
        z=np.where(v==1)[0]
        if len(z)>=5 and z[-1]<len(v)-3 and v[z[0]:z[-1]+1].all() and u[z[-1]+2:].sum()==0: g[r]=y[z[-1]+1]
    print(nm,'exits',g[g>0].value_counts().sort_index().to_dict(),'always',(g==0).sum())
    for l,s in (('',None),(' dist',dist)): r=es(W[g!=-1],g,[c.c1,c.c2],range(2002,2017),(-5,-4,-3,-2),(0,1,2),strata=s,minn=8); show(r,f'{nm} exit, log fare{l}',(3,5,7)) if r else print('none')
for nm,lo in (('monopoly',.9),('dominant',.8)):
    M=p.pivot(index='r',columns='year',values='ms'); 
    S=(M>=lo).astype(int).where(M.notna()); g=pd.Series(-1,S.index)
    for r in S.index:
        v=S.loc[r].dropna(); 
        if len(v)<15: continue
        if v.max()==0: g[r]=0; continue
        t=v.idxmax()
        if v.iloc[0]==0 and v.loc[t:].mean()>=.8 and (v.loc[:t].sum()==1): g[r]=t
    print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum()); r=es(W[g!=-1],g,[c.c1,c.c2],range(2002,2017),(-5,-4,-3,-2),(0,1,2),strata=dist,minn=10); show(r,f'route becomes {nm}, log fare',(3,5,7)) if r else print('none')
