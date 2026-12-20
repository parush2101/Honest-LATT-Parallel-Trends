from sch import *
W=log100(E.pivot_table(index='ncessch',columns='year',values='enrollment',aggfunc='first').loc[:,1995:2023].astype(float)); trad=[i for i in W.index if i in geo.index and chm[i]!=1]; W=W.loc[trad]
lea=pd.Series(W.index.str[:7],W.index); st=pd.Series(W.index.str[:2],W.index); lv=d[d.ncessch.isin(W.index)].groupby('ncessch').school_level.median()
c=geo.join(first.rename('f')).join(chm).query('charter==1 and f>=1999')
fr=E.pivot_table(index='ncessch',columns='year',values='free_or_reduced_price_lunch',aggfunc='first'); en=E.pivot_table(index='ncessch',columns='year',values='enrollment',aggfunc='first'); F=(100*fr/en).clip(0,100).loc[:,1998:2023].reindex(trad).astype(float)
T=lambda x:x[:2]
for R in (1.5,3):
    g=near(c.la,c.lo,c.f,trad,R,2*R); g[(g>0)&(g<=1999)]=-1
    for nm,Y,G in (('log enrollment',W,range(2001,2019)),('pct free lunch',F,range(2004,2019))):
        for o in (None,'s'): screen(es_cell(Y[(g!=-1).values],g,lea,G,(-5,-4,-3,-2),(0,1,2,3,4),outer=None if o is None else st,minc=10,top=T),(1,2,3,5),f'Charter {R}km, nearby public schools {nm}, {"within district" if o is None else "state controls"}')
dead=geo.join(last.rename('l')).join(first.rename('f')).join(chm).query('l<2022 and l-f>=8 and charter!=1')
g=near(dead.la,dead.lo,dead.l+1,trad,2,4); al=W.index[W.loc[:,1998:2022].notna().all(axis=1)]
for o in (None,'s'): screen(es_cell(W.loc[al][(g.loc[al]!=-1).values],g,lea,range(2001,2019),(-5,-4,-3,-2),(0,1,2,3,4),outer=None if o is None else st,minc=10,top=T),(1,2,3,5),f'School closure 2km, nearby log enrollment, {"within district" if o is None else "state controls"}')
