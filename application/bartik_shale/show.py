from common import *
import quick
def show(r,lab,cs):
    quick.screen(r,cs,lab)
    for c in cs:
        for nm,dr in (('all',()),):
            h=hybrid(r,c,(0,c)); 
            if h and len(h['keep'])<len(r['G']): print(f"      c={c} keeps {len(h['keep'])}/{len(r['G'])} cells {h['n']}/{r['nn'].sum()} LATT {h['LATT']:+.2f}({h['se']:.2f}) gap {h['gap']:+.2f}({h['sgap']:.2f}) adj [{h['lo']:+.2f},{h['hi']:+.2f}] M=c [{h['ci'][c][0]:+.2f},{h['ci'][c][1]:+.2f}] breakdown for zero {h['mstar']:.2f}")
    L=[hybrid(r,cs[1],drop=(g,)) for g in r['G']]; L=[x for x in L if x]; L and print('      leave one cohort out: ATT',np.round([min(x['ATT'] for x in L),max(x['ATT'] for x in L)],2),'LATT',np.round([min(x['LATT'] for x in L),max(x['LATT'] for x in L)],2))
