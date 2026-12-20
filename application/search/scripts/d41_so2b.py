from d35_air import *
from d19_leads import show
q=m[m['Parameter Code']==42401]; W=q.pivot(index='s',columns='Year',values='v'); W=100*np.log(W.where(W>0)); ll=q.groupby('s')[['la','lo']].first().loc[W.index]; cell=pd.Series(W.index.str[:5],W.index); one=pd.Series('us',W.index)
a=rc[rc.la.notna()]; live_=op[op.coal&op.la.notna()]; dr=hav(ll.la.values[:,None],ll.lo.values[:,None],a.la.values[None],a.lo.values[None]); dl=hav(ll.la.values[:,None],ll.lo.values[:,None],live_.la.values[None],live_.lo.values[None])
yy=a.y.values; mw=a.mw.fillna(0).values; YR=range(1990,2024)
def timing(R,ctrl,thr=100):
    cum=np.array([((dr<=R)*(mw*(yy<=y))[None]).sum(1) for y in YR]).T; g=np.zeros(len(W),int); hit=cum>=thr; t=hit.any(1); g[t]=np.array(list(YR))[hit.argmax(1)][t]
    has=((dl<=R)*live_.mw.fillna(0).values[None]).sum(1)>=thr
    if ctrl=='coal': g[(g==0)&~has]=-1
    else: g[(g==0)&((dr<=2*R).any(1))]=-1
    g[(g==1990)]=-1; return pd.Series(g,W.index)
for R,ctrl in ((25,'coal'),(15,'coal'),(40,'coal'),(25,'all')):
    g=timing(R,ctrl); i=g.index[g!=-1]; print('##',R,ctrl,'control counties',cell[g==0].nunique()); r=es_cell(W.loc[i],g[i],cell[i],range(1994,2021),(-4,-3,-2),(0,1,2,3),outer=one[i],minc=5,top=T)
    if not r: print('none'); continue
    show(r,f'{"MAIN " if (R,ctrl)==(25,"coal") else ""}SO2 first 100MW coal retired {R}km, {ctrl} controls',(10,15,20)); pr('   placebo',placebo(W.loc[i],g[i],cell[i],one[i],range(1994,2021),(-4,-3,-2),(0,1,2,3),top=T,draws=300,minc=5,cgrid=(10,15,20)))
