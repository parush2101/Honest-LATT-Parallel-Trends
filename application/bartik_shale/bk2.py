from bea import *
from d19_leads import show
from pr import pr
from quick import placebo,es_cell,hybrid
p=R6+'icpsr_231454/data/Data/Output/Final/Stata/county_clean_long.dta'; c=['year','fips','shale_play1','playyear1','x4valSMq4_rystad1','emp_tot','pop_tot','playCount']
d=pd.read_stata(p,columns=c,convert_categoricals=False); d['f']=d.fips.astype(int).astype(str).str.zfill(5); u=d.groupby('f')[['shale_play1','playyear1','x4valSMq4_rystad1']].first(); u=u[u.x4valSMq4_rystad1.notna()&u.playyear1.notna()]
g=(u.playyear1*(u.x4valSMq4_rystad1==1)).astype(int); play=u.shale_play1.astype(int).astype(str); cell=pd.Series(g.index,g.index); G0=range(1999,2016); PRE=(-5,-4,-3,-2); POST=(0,1,2,3,4)
e=d[d.emp_tot>0].drop_duplicates(['f','year']).pivot(index='f',columns='year',values='emp_tot'); q=d[d.pop_tot>0].drop_duplicates(['f','year']).pivot(index='f',columns='year',values='pop_tot'); O=dict(B); O['QCEW employment']=log100(e); O['authors population']=log100(q)
def run(k,lab,keep=None,G=G0,pre=PRE,post=POST,cs=(2,3,5),pl=0,out=play,gg=g,minc=4,top=None,nyt=False):
    i=gg.index[gg!=-1].intersection(O[k].index); i=i if keep is None else i[[bool(keep(x)) for x in i]]; i=i[gg[i]>0] if nyt else i
    r=es_cell(O[k].loc[i],gg[i],cell[i],G,pre,post,outer=out[i],minc=minc,top=top,nyt=nyt)
    if r is None: print(lab,k,'none'); return
    show(r,f'{lab}: {k}',cs); 
    if pl: pr('   placebo',placebo(O[k].loc[i],gg[i],cell[i],out[i],G,pre,post,top=top,minc=minc,draws=pl,cgrid=cs))
    return r
