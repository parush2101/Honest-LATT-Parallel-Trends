from geo import *
from pr import *
from d19_leads import show
import sch
c=pd.Series(W0.index.str[:5],W0.index); s=pd.Series(W0.index.str[:2],W0.index); T=lambda x:x[:2]; A=((-5,-4,-3,-2),(0,1,2,3,4)); GG=range(2001,2019)
S=sch.geo.join(sch.first.rename('f')).join(sch.chm).join(sch.E.groupby('ncessch').enrollment.max().rename('mx')); 
for mn in (250,400,600):
  for R in (1,2,3):
    e=S[(S.charter!=1)&(S.f>=1999)&(S.mx>=mn)]; g=expose(e.la,e.lo,e.f,R,2*R); i=(g!=-1).values
    for on,o in (('state',s),('county',c)):
        r=es_cell(W0[i],g[i],c[i],GG,*A,outer=o[i] if on=='state' else None,minc=10,top=T); show(r,f'New public school>={mn} {R}km, {on} ctrl',(1,1.5,2))
    if R==2: j=(g>0).values; r=es_cell(W0[j],g[j],c[j],range(2001,2015),*A,outer=s[j],minc=10,top=T,nyt=True); show(r,f'New public school>={mn} {R}km, later-treated',(1,1.5,2))
