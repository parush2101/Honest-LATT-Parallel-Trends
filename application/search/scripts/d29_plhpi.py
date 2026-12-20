from geo import *
from pr import *
import sch,sys,glob; from dbf import dbf
c=pd.Series(W0.index.str[:5],W0.index); s=pd.Series(W0.index.str[:2],W0.index); T=lambda x:x[:2]; pre,post=(-5,-4,-3,-2),(0,1,2,3,4)
def go(nm,g,G,mc=10):
    i=(g!=-1).values
    for on,o in (('state ctrl',s),('within county',c)):
        try: pr(f'{nm}, {on}',placebo(W0[i],g[i],c[i],s[i] if on=='state ctrl' else c[i],G,pre,post,top=T,draws=200,minc=mc)) if on=='state ctrl' else None
        except Exception as e: print(nm,on,repr(e)[:100])
d=pd.read_pickle(R6+'hud/lihtc.pkl'); d['yr']=pd.to_numeric(d.YR_PIS,errors='coerce'); d=d[d.yr.between(1985,2023)&d.y.notna()]; n=pd.to_numeric(d.N_UNITS,errors='coerce'); first=expose(d.y,d.x,d.yr,1,2)
for mn in (20,50,100):
    e=d[(d.TYPE=='2')&(n>=mn)]; g=expose(e.y,e.x,e.yr,1,2); g[(g>0)&(first<g)]=-1; g[(g==0)&(first!=0)]=-1; go(f'LIHTC rehab>={mn}',g,range(1992,2019))
e=d[n>=50]; go('LIHTC all>=50 1km',expose(e.y,e.x,e.yr,1,2),range(1992,2019))
S=sch.geo.join(sch.first.rename('f')).join(sch.last.rename('l')).join(sch.chm).join(sch.E.groupby('ncessch').enrollment.max().rename('mx'))
e=S[(S.charter==1)&(S.f>=1999)]
for R in (1.5,2,3): go(f'Charter HPI {R}km',expose(e.la,e.lo,e.f,R,2*R),range(2001,2019))
e=S[(S.charter!=1)&(S.f>=1999)&(S.mx>=400)]
for R in (1,2): go(f'New public school HPI {R}km',expose(e.la,e.lo,e.f,R,2*R),range(2001,2019))
f=dbf(glob.glob(R6+'fire/x/**/*.dbf',recursive=True)[0]); f['y']=pd.to_numeric(f.ig_date.str[:4]); f=f[(f.incid_type=='Wildfire')&(f.burnbndac.astype(float)>=5000)]; go('Wildfire 10km',expose(f.burnbndlat,f.burnbndlon,f.y,10,20),range(1995,2020))
