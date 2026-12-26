"""Spatial (Conley) standard errors for the pooled estimate and the LATT, and pre-trends and effects by play."""
from bk_ctrl import *
K={2003,2007,2008,2009,2012}; W=O['population']; i=g.index[g!=-1].intersection(W.index)
xy=pd.read_stata(p,columns=['fips','point_x','point_y'],convert_categoricals=False).drop_duplicates('fips'); xy['f']=xy.fips.astype(int).astype(str).str.zfill(5); xy=xy.set_index('f'); print(xy.point_x.describe()[['min','max']].tolist(),xy.point_y.describe()[['min','max']].tolist())
def infl(yy,ev):
    P=[y for y in yy]; T=[f for f in i if g[f] in P]; N=len(T); I={}; est=0; tot={}
    for y in P:
        X=(W.loc[i,[y+e for e in ev]].mean(axis=1)-W.loc[i,y-1]); t=[f for f in i if g[f]==y]; adj={}
        for q in set(play[t]):
            c=X[[f for f in i if g[f]==0 and play[f]==q]]; tq=[f for f in t if play[f]==q]
            for f in tq: adj[f]=X[f]-c.mean()
            for f in c.index: I[f]=I.get(f,0)-len(tq)/N*(X[f]-c.mean())/len(c)
        m=np.mean(list(adj.values())); est+=sum(adj.values())/N
        for f in adj: I[f]=I.get(f,0)+(adj[f]-m)/N
    return est,pd.Series(I)
def D(ix):
    a=np.radians(xy.loc[ix,['point_x','point_y']].astype(float).values); lo,la=a.T; h=np.sin((la[:,None]-la)/2)**2+np.cos(la[:,None])*np.cos(la)*np.sin((lo[:,None]-lo)/2)**2; return 12742*np.arcsin(np.sqrt(np.clip(h,0,1)))
post=range(5)
allg=[y for y in sorted(set(g[i])) if y>0 and (g[i]==y).sum()>=4]
for lab,yy in (('ATT',allg),('LATT',sorted(K))):
    e,I=infl(yy,post); d=D(I.index); v=I.values; print(lab,len(I),round(e,3),'county',round(np.sqrt(v@v),3),{c:round(float(np.sqrt(v@(np.clip(1-d/c,0,1)@v))),3) for c in (50,100,200,300,500)},{'uniform %d'%c:round(float(np.sqrt(max(v@((d<=c)@v),0))),3) for c in (100,200)})
    st=pd.Series(v,I.index).groupby(I.index.str[:2]).sum(); pl=pd.Series(v,I.index).groupby(play[I.index]).sum(); print('  state',round(np.sqrt((st**2).sum()),3),'play',round(np.sqrt((pl**2).sum()),3))
print('by play: year play nT pre(-5..-2) max |pre| se, effect')
for y in allg:
    for q in sorted(set(play[[f for f in i if g[f]==y]])):
        t=[f for f in i if g[f]==y and play[f]==q]; c=[f for f in i if g[f]==0 and play[f]==q]
        if len(t)<1 or len(c)<3: print(y,q,len(t),len(c),'few'); continue
        X=lambda e:W[y+e]-W[y-1]; pre=[X(e)[t].mean()-X(e)[c].mean() for e in PRE]; po=np.mean([X(e)[t].mean()-X(e)[c].mean() for e in post]); print(y,q,len(t),len(c),np.round(pre,1),'max %.1f'%max(map(abs,pre)),'eff %.2f'%po)
