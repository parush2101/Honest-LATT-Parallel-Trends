from sch import *
from quick import hybrid
W=log100(E.pivot_table(index='ncessch',columns='year',values='enrollment',aggfunc='first').loc[:,1995:2023].astype(float)); trad=[i for i in W.index if i in geo.index and chm[i]!=1]; W=W.loc[trad]
lv0=d[d.school_level>0].groupby('ncessch').school_level.agg(lambda x:x.mode()[0]); mx=E.groupby('ncessch').enrollment.max(); S=geo.join(first.rename('f')).join(chm).join(mx.rename('mx')).join(lv0.rename('lv')); S=S[(S.charter==1)&(S.f>=1999)]
T=lambda x:x[:2]; rows=[]
def design(mn,R,lev,ctrl,clean=True):
    ev=S[(S.mx>=mn)&((S.lv==lev) if lev else True)]; ids=W.index if not lev else lv0.index[lv0==lev].intersection(W.index); g=near(ev.la,ev.lo,ev.f,ids,R,2*R)
    if clean: # first charter of any size must be this one, controls have no charter at all in the outer ring
        a=S if not lev else S[(S.lv==lev)]; f0=near(a.la,a.lo,a.f,ids,R,2*R); g[(g>0)&(f0<g)]=-1; g[(g==0)&(f0!=0)]=-1
    lea=pd.Series(ids.str[:7],ids); st=pd.Series(ids.str[:2],ids); i=(g!=-1).values
    return es_cell(W.loc[ids][i],g,lea,range(2001,2019),(-5,-4,-3,-2),(0,1,2,3,4),outer=None if ctrl=='district' else st,minc=10,top=T)
if __name__=='__main__':
    for lev,ln in ((1,'elementary'),(None,'all levels')):
      for mn in (0,250,400):
        for R in (1,1.5,2,3,5):
          for ctrl in ('state','district'):
            r=design(mn,R,lev,ctrl)
            if r is None: continue
            z=screen(r,(1,1.5,2,3),f'Charter>={mn} {R}km {ln} {ctrl}')
            for c in (1,1.5,2,3):
                h=hybrid(r,c,(c,))
                if h and len(h['keep'])<len(r['G']): rows.append((ln,mn,R,ctrl,c,len(h['keep']),len(r['G']),h['ATT'],h['sA'],z['pf'],z['ph'],h['LATT'],h['se'],h['lo'],h['hi'],h['ci'][c][0],h['ci'][c][1]))
    q=pd.DataFrame(rows,columns='level size km ctrl c kept G ATT sATT flat differ LATT sLATT lo hi loM hiM'.split()); q.to_csv('../charter_grid.csv',index=False); q['good']=(q.hiM<0); print(q[q.good].round(2).to_string()); print('pattern share',((q.flat>.05)&(q.differ<.05)).groupby([q.level,q.ctrl]).mean())
