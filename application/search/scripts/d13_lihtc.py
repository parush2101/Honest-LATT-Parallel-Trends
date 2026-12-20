from geo import *
d=pd.read_pickle(R6+'hud/lihtc.pkl'); yc=[c for c in d if c.upper() in ('YR_PIS','YRPIS')][0]; d['yr']=pd.to_numeric(d[yc],errors='coerce'); print(d.yr.value_counts().sort_index().to_dict()); d=d[d.yr.between(1985,2023)&d.y.notna()]
u=[c for c in d if c.upper() in ('N_UNITS',)]; 
T=lambda x:x[:2]
for mn in (0,50):
    e=d if mn==0 else d[pd.to_numeric(d[u[0]],errors='coerce')>=mn]
    for R in (1,2):
        g=expose(e.y,e.x,e.yr,R,2*R)
        for o in (None,'s'): cellhouse(g,f'LIHTC >= {mn} units {R}km',range(1992,2019),outer=o,top=T)
