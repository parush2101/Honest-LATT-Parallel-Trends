from common import *
p=pd.read_pickle(R6+'air/panel.pkl'); p=p[(p.year<=2019)&(p.q>=3)]
W=log100(p.pivot(index='r',columns='year',values='fare')); Q=log100(p.pivot(index='r',columns='year',values='pax')); full=W.index[W.notna().sum(axis=1)>=15]; c=p.groupby('r').agg(c1=('c1','first'),c2=('c2','first'),mi=('mi','first'))
dist=pd.cut(c.mi,[0,500,1000,1500,9999]).astype(str)
for k,nm in (('wn','Southwest'),('lcc','any low-cost carrier'),('fl','AirTran'),('b6','JetBlue'),('nk','Spirit'),('f9','Frontier'),('g4','Allegiant')):
    T=p[p[k]>=2].groupby('r').year.min(); ever=p[p[k]>0].groupby('r').year.min()
    g=pd.Series(0,W.index); g[ever.index]=-1; g[T.index]=np.where(ever[T.index]>=T-1,T,-1)
    g[g.isin([1996])]=-1; i=W.index.isin(full)&(g!=-1).values
    for Y,nv in ((W,'fare'),(Q,'passengers')):
        for lab,kw in (('',{}),(' dist strata',dict(strata=dist))):
            screen(es(Y[i],g,[c.c1,c.c2],range(2001,2018),(-5,-4,-3,-2),(0,1,2),minn=15,**kw),(3,5,7,10),f'{nm} entry, log {nv}{lab}')
