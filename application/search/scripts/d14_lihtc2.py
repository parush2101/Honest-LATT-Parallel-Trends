from geo import *
d=pd.read_pickle(R6+'hud/lihtc.pkl'); d['yr']=pd.to_numeric(d.YR_PIS,errors='coerce'); bad=~d.yr.between(1985,2023); d=d[~bad&d.y.notna()]; n=pd.to_numeric(d.N_UNITS,errors='coerce'); T=lambda x:x[:2]
print('QCT',d.QCT.value_counts().to_dict(),'type',d.TYPE.value_counts().to_dict())
for nm,m in (('poor tract (QCT)',d.QCT=='1'),('not QCT',d.QCT=='2'),('new construction',d.TYPE=='1'),('rehab',d.TYPE=='2')):
  for mn in (20,50,100):
    for R in (.7,1):
        first=expose(d.y,d.x,d.yr,R,2*R); e=d[m&(n>=mn)]; g=expose(e.y,e.x,e.yr,R,2*R); g[(g>0)&(first<g)]=-1; g[(g==0)&(first!=0)]=-1
        for o in (None,'s'): cellhouse(g,f'LIHTC {nm} >={mn} {R}km first',range(1992,2019),outer=o,top=T)
