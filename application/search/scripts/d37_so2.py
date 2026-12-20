from d35_air import *
from d19_leads import show
q=m[m['Parameter Code']==42401]; W=q.pivot(index='s',columns='Year',values='v'); W=100*np.log(W.where(W>0)); ll=q.groupby('s')[['la','lo']].first().loc[W.index]; cell=pd.Series(W.index.str[:5],W.index); one=pd.Series('us',W.index)
def G(e,R): 
    dd=hav(ll.la.values[:,None],ll.lo.values[:,None],e.la.values[None],e.lo.values[None]); g=pd.Series(np.where(dd<=R,e.y.values[None],9999).min(1),W.index).astype(int); g[g==9999]=0; g[(g==0)&(dd<=2*R).any(1)]=-1; return g
for mw in (50,200):
  for R in (15,25,40):
    g=G(pl[pl.mw>=mw],R); i=g.index[g!=-1]
    for mc in (4,):
        r=es_cell(W.loc[i],g[i],cell[i],range(1997,2020),(-4,-3,-2),(0,1,2,3),outer=one[i],minc=mc,top=T)
        if r: show(r,f'SO2 coal>={mw}MW {R}km minc{mc}',(10,15,20)); pr('   placebo',placebo(W.loc[i],g[i],cell[i],one[i],range(1997,2020),(-4,-3,-2),(0,1,2,3),top=T,draws=150,minc=mc,cgrid=(10,15,20)))
