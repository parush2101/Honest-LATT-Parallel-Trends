from ip import *
d=pd.read_pickle(R6+'ipeds/panel.pkl').drop_duplicates(['unitid','y']); P=lambda v:d.pivot(index='unitid',columns='y',values=v)
st=d.dropna(subset=['stabbr']).groupby('unitid').stabbr.first(); ct=d.dropna(subset=['control']).groupby('unitid').control.agg(lambda x:x.mode()[0]); lev=d.dropna(subset=['iclevel']).groupby('unitid').iclevel.agg(lambda x:x.mode()[0])
Y={'applications':log100(P('app')),'enrollment':log100(P('tot')),'admit rate pp':(100*P('adm')/P('app')).where(P('app')>0)}
def onset(S,first=2):
    "absorbing 0->1 adopters; S: 1/0/nan"
    f=S.apply(lambda r:r.dropna(),axis=1) if False else S; g=pd.Series(-1,S.index)
    A=S.ffill(axis=1); on=A.eq(1); ever=on.any(axis=1); g[~ever]=0; t=on.idxmax(axis=1); 
    for u in S.index[ever]:
        r=A.loc[u].dropna(); 
        if r.iloc[0]==0 and (r.loc[t[u]:]==1).all(): g[u]=t[u]
    return g
def go(g,nm,units,G,outs,pre=(-5,-4,-3,-2),post=(0,1,2,3),minn=10,strata=None):
    for o in outs:
        W=Y[o]; W=W[W.index.isin(units)]; cs=(1,2,3) if 'pp' in o else (2,3,5,7,10)
        for s,l in ((None,''),(strata,' strata')): screen(es(W,g,st,G,pre,post,strata=s,minn=minn),cs,f'{nm}, {o}{l}')
four=lev.index[(lev==1)&ct.isin([1,2])]; two=lev.index[lev.isin([1,2])&ct.isin([1,2])]
t=P('test'); S=t.where(t.isin([1,2,3,5])).replace({1:0,2:1,3:1,5:1}); g=onset(S); print('test optional',g[g>0].value_counts().sort_index().to_dict(),(g==0).sum()); g2=g.copy(); go(g,'Test-optional admission',four,range(2006,2020),('applications','enrollment','admit rate pp'),strata=ct)
f=P('foot').replace({2:0}); f=f.where(f.isin([0,1])); g=onset(f); print('football',g[g>0].value_counts().sort_index().to_dict()); go(g,'Adds football',four,range(2006,2020),('applications','enrollment'),minn=5)
N=P('instnm'); U=N.apply(lambda c:c.str.contains('univ',case=False)).astype(float).where(N.notna()); C=N.apply(lambda c:c.str.contains('college|institute',case=False)).astype(float).where(N.notna())
g=onset(U); ok=C.loc[:,2002:2006].max(axis=1)==1; print('college->university',g[(g>0)&ok].value_counts().sort_index().to_dict()); go(g,'College renamed university',four.intersection(ok.index[ok]),range(2007,2019),('applications','enrollment'),minn=8,strata=ct)
h=P('hloffer'); 
for nm,S,un in (('First graduate degree',h.ge(7).astype(float).where((h>=0)&(h<=9)),four),('First doctorate',h.ge(9).astype(float).where((h>=0)&(h<=9)),four),('2-year college adds bachelor',h.ge(5).astype(float).where((h>=0)&(h<=9)),lev.index[ct==1])):
    g=onset(S); g[(S.mean(axis=1)==0)&False]=0; print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum()); go(g,nm,un,range(2007,2018),('enrollment',),minn=10,strata=ct)
