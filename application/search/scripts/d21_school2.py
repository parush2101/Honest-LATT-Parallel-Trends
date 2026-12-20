from sch import *
from d19_leads import show
W=log100(E.pivot_table(index='ncessch',columns='year',values='enrollment',aggfunc='first').loc[:,1995:2023].astype(float)); trad=[i for i in W.index if i in geo.index and chm[i]!=1]; W=W.loc[trad]
lv=d[d.ncessch.isin(W.index)&(d.school_level>0)].groupby('ncessch').school_level.median(); mx=E.groupby('ncessch').enrollment.max(); lv0=d[d.school_level>0].groupby('ncessch').school_level.median(); T=lambda x:x[:2]
S=geo.join(first.rename('f')).join(last.rename('l')).join(chm).join(mx.rename('mx')).join(lv0.rename('lv')); 
bef=E.merge(last.rename('l'),left_on='ncessch',right_index=True); bef=bef[bef.year==bef.l-2].set_index('ncessch').enrollment; S['before']=bef
def run(ev,yr,nm,R,G,level=1,minc=10):
    ev=ev[ev.lv==level]; ids=lv.index[lv==level].intersection(W.index); W1=W.loc[ids]; g=near(ev.la,ev.lo,yr[ev.index],ids,R,2*R); g=g.reindex(ids); lea=pd.Series(ids.str[:7],ids); st=pd.Series(ids.str[:2],ids); i=(g!=-1).values
    for o in (None,'s'):
        r=es_cell(W1[i],g,lea,G,(-5,-4,-3,-2),(0,1,2,3,4),outer=None if o is None else st,minc=minc,top=T); show(r,f'{nm} {R}km elem, {"in district" if o is None else "state ctrl"}',(2,3,5)) if r else print(nm,R,'none')
op=S[(S.f>=2000)&(S.f<=2022)&(S.mx>=250)]; cl=S[(S.l>=1999)&(S.l<=2021)&(S.before>=150)&(S.f<=S.l-6)]
for R in (1,2,3):
    run(cl[cl.charter!=1],S.l+1,'Closure >=150 pupils',R,range(2001,2019)); run(op[op.charter!=1],S.f,'New public school >=250',R,range(2001,2019)); run(op[op.charter==1],S.f,'New charter >=250',R,range(2001,2019))
