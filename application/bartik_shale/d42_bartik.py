from bea import *
from d19_leads import show
from pr import pr
from quick import placebo
p=R6+'icpsr_231454/data/Data/Output/Final/Stata/county_clean_long.dta'; c=['year','fips','shale_play1','playyear1','x4valSMq4_rystad1','emp_tot','pop_tot','totAll_J']
d=pd.read_stata(p,columns=c,convert_categoricals=False); d['f']=d.fips.astype(int).astype(str).str.zfill(5); print(d.year.min(),d.year.max(),d.x4valSMq4_rystad1.value_counts(dropna=False).to_dict())
u=d.groupby('f')[['shale_play1','playyear1','x4valSMq4_rystad1']].first(); u=u[(u.shale_play1.astype(str)!='')&u.x4valSMq4_rystad1.notna()&u.playyear1.notna()]; print(len(u)); print(u[u.x4valSMq4_rystad1==1].groupby(['playyear1','shale_play1']).size())
g=(u.playyear1*(u.x4valSMq4_rystad1==1)).astype(int); e=d[d.emp_tot>0].drop_duplicates(['f','year']).pivot(index='f',columns='year',values='emp_tot'); O=dict(B); O['QCEW employment']=log100(e)
play=u.shale_play1.astype(str); cell=pd.Series(g.index,g.index); yrg=range(1999,2016)
for k in O:
    i=g.index.intersection(O[k].index)
    for nm,o,tp in (('same play, county clusters',play,None),('same play, play clusters',play,lambda f:play[f])):
        r=es_cell(O[k].loc[i],g[i],cell[i],yrg,(-5,-4,-3,-2),(0,1,2,3,4),outer=o[i],minc=4,top=tp)
        if r is None: print(k,'none'); continue
        show(r,f'Bartik top-quartile, {nm}: {k}',(2,3,5))
    pr('   placebo '+k,placebo(O[k].loc[i],g[i],cell[i],o[i],yrg,(-5,-4,-3,-2),(0,1,2,3,4),minc=4,draws=200,cgrid=(2,3,5)))
