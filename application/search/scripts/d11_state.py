from geo import *
import glob; from dbf import dbf
T=lambda x:x[:2]
f=dbf(glob.glob(R6+'fire/x/**/*.dbf',recursive=True)[0]); f['y']=pd.to_numeric(f.ig_date.str[:4]); f=f[(f.incid_type=='Wildfire')]; f['a']=f.burnbndac.astype(float)
for A in (1000,5000,10000):
  for R in (10,15,20):
    e=f[f.a>=A]; g=expose(e.burnbndlat,e.burnbndlon,e.y,R,2*R); cellhouse(g,f'Wildfire >{A}ac {R}km',range(1995,2020),outer='s',top=T)
c=pd.read_csv(R6+'edu/charter.csv',dtype={'ncessch':str}); c=c[(c.enrollment>0)&(c.latitude.abs()>5)]; c=c.groupby('ncessch').agg(y=('year','min'),la=('latitude','last'),lo=('longitude','last'))
for R in (1.5,2,3):
    g=expose(c.la,c.lo,c.y,R,2*R); cellhouse(g,f'Charter {R}km',range(2003,2018),outer='s',top=T); cellhouse(g,f'Charter {R}km',range(2003,2018),top=T)
