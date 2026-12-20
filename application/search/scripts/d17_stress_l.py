from geo import *
d=pd.read_pickle(R6+'hud/lihtc.pkl'); d['yr']=pd.to_numeric(d.YR_PIS,errors='coerce'); d=d[d.yr.between(1985,2023)&d.y.notna()]; n=pd.to_numeric(d.N_UNITS,errors='coerce'); T=lambda x:x[:2]
for mn in (20,50,100):
    R=1; first=expose(d.y,d.x,d.yr,R,2*R); e=d[(d.TYPE=='2')&(n>=mn)]; g=expose(e.y,e.x,e.yr,R,2*R); g[(g>0)&(first<g)]=-1; g[(g==0)&(first!=0)]=-1
    c=pd.Series(W0.index.str[:5],W0.index); s=pd.Series(W0.index.str[:2],W0.index)
    i=g>0 # controls: places getting their first project more than 4 years later
    for lab,o in (('same state later-treated',s),('any later-treated',pd.Series('all',W0.index))): screen(es_cell(W0[i],g,c,range(1992,2014),(-5,-4,-3,-2),(0,1,2,3,4),outer=o,nyt=True,top=T),(1,2,3,5),f'LIHTC rehab>={mn} 1km, {lab}')
    for base in (-1,-2): cellhouse(g,f'LIHTC rehab>={mn} 1km, longer pre',range(1992,2019),pre=(-7,-6,-5,-4,-3,-2),outer='s',top=T)
