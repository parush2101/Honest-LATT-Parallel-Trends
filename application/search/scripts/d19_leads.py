from geo import *
import quick
def show(r,lab,cs):
    quick.screen(r,cs,lab)
    for c in cs:
        for nm,dr in (('all',()),):
            h=hybrid(r,c,(0,c)); 
            if h and len(h['keep'])<len(r['G']): print(f"      c={c} keeps {len(h['keep'])}/{len(r['G'])} cells {h['n']}/{r['nn'].sum()} LATT {h['LATT']:+.2f}({h['se']:.2f}) gap {h['gap']:+.2f}({h['sgap']:.2f}) adj [{h['lo']:+.2f},{h['hi']:+.2f}] M=c [{h['ci'][c][0]:+.2f},{h['ci'][c][1]:+.2f}] breakdown for zero {h['mstar']:.2f}")
    L=[hybrid(r,cs[1],drop=(g,)) for g in r['G']]; L=[x for x in L if x]; L and print('      leave one cohort out: ATT',np.round([min(x['ATT'] for x in L),max(x['ATT'] for x in L)],2),'LATT',np.round([min(x['LATT'] for x in L),max(x['LATT'] for x in L)],2))
if __name__=='__main__':
    d=pd.read_pickle(R6+'hud/lihtc.pkl'); d['yr']=pd.to_numeric(d.YR_PIS,errors='coerce'); d=d[d.yr.between(1985,2023)&d.y.notna()]; n=pd.to_numeric(d.N_UNITS,errors='coerce'); T=lambda x:x[:2]; c=pd.Series(W0.index.str[:5],W0.index); s=pd.Series(W0.index.str[:2],W0.index)
    for mn in (0,20,50,100):
        e=d[(d.TYPE=='2')&((n>=mn)|(mn==0))]; first=expose(d.y,d.x,d.yr,1,2)
        for lab,clean in (('first LIHTC of any kind',True),('first rehab, other LIHTC ignored',False)):
            g=expose(e.y,e.x,e.yr,1,2)
            if clean: g[(g>0)&(first<g)]=-1; g[(g==0)&(first!=0)]=-1
            show(es_cell(W0[g!=-1],g,c,range(1992,2019),(-5,-4,-3,-2),(0,1,2,3,4),outer=s,top=T),f'LIHTC rehab >={mn}, {lab}',(1,2,3))
