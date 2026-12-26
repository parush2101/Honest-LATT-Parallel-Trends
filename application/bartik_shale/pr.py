from quick import placebo
import numpy as np
def pr(nm,r):
    a=r['actual']; pp=r['placebo_p']; hit='***' if pp['flat']>.05 and pp['differ']<.05 and pp['att']<.05 else '   '
    print(f"{hit} {nm}: ATT {a['att']:+.2f} t={a['t']:.1f} | PLACEBO p: flat {pp['flat']:.3f} differ {pp['differ']:.3f} spread {pp['spread']:.3f} ATT {pp['att']:.3f} | spread {a['spread']:.2f} vs {r['spread_med']:.2f} | kept {np.round(a['kept'],2)} vs {np.round(r['kept_med'],2)} | size differ {r['size']['differ']:.2f}",flush=True)
