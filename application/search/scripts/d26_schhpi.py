from geo import *
import sch
E=sch.E; S=sch.geo.join(sch.first.rename('f')).join(sch.last.rename('l')).join(sch.chm).join(E.groupby('ncessch').enrollment.max().rename('mx')); T=lambda x:x[:2]
for nm,e,y in (('School closure',S[(S.charter!=1)&(S.l.between(1999,2021))&(S.f<=S.l-6)&(S.mx>=250)],lambda e:e.l+1),('New public school',S[(S.charter!=1)&(S.f>=1999)&(S.mx>=400)],lambda e:e.f),('New charter >=250',S[(S.charter==1)&(S.f>=1999)&(S.mx>=250)],lambda e:e.f)):
    for R in (1,2):
        g=expose(e.la,e.lo,y(e),R,2*R)
        for o in (None,'s'): cellhouse(g,f'{nm} {R}km HPI',range(2001,2019),outer=o,top=T)
