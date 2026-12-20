import json
from d23_charter import *
from quick import placebo
def pr(nm,r): a=r['actual']; print(f"{nm}: nominal flat {a['pflat']:.3f} differ {a['pdiffer']:.3f} | PLACEBO p flat {r['placebo_p']['flat']:.3f} differ {r['placebo_p']['differ']:.3f} spread {r['placebo_p']['spread']:.3f} ATT {r['placebo_p']['att']:.3f} | size flat {r['size']['flat']:.2f} differ {r['size']['differ']:.2f} att {r['size']['att']:.2f} | spread {a['spread']:.2f} vs median {r['spread_med']:.2f} | kept share {np.round(a['kept'],2)} vs {np.round(r['kept_med'],2)}",flush=True)
def dat(mn,R,lev):
    ev=S[(S.mx>=mn)&((S.lv==lev) if lev else True)]; ids=W.index if not lev else lv0.index[lv0==lev].intersection(W.index); g=near(ev.la,ev.lo,ev.f,ids,R,2*R); a=S if not lev else S[(S.lv==lev)]; f0=near(a.la,a.lo,a.f,ids,R,2*R); g[(g>0)&(f0<g)]=-1; g[(g==0)&(f0!=0)]=-1; i=(g!=-1).values
    return W.loc[ids][i],g[i],pd.Series(ids.str[:7],ids)[i],pd.Series(ids.str[:2],ids)[i]
if __name__=='__main__':
    for mn,R,lev in ((250,2,1),(0,2,1),(250,1.5,1),(250,2,None)):
        w,g,l,s=dat(mn,R,lev)
        for tn,tp in (('state clusters',T),('district clusters',None)): pr(f'Charter>={mn} {R}km lev{lev} {tn}',placebo(w,g,l,s,range(2001,2019),(-5,-4,-3,-2),(0,1,2,3,4),top=tp,draws=200))
