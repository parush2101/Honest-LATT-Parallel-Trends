"""Placebo-calibrated inference for the within-play design: scale the county-clustered covariance so the SE of the pooled
estimate matches the spread of pooled estimates across placebo designs (random comparison counties of the same play)."""
from bk2 import *
import sys,json,openpyxl
k=sys.argv[1]; OUT=R6+'../../honest-latt-sim/application/bartik_shale/'
if k=='county HPI':
    rows=[(r[2],int(r[3]),float(r[5])) for i,r in enumerate(openpyxl.load_workbook(R6+'../../honest-latt-sim/application/housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)) if i>6 and isinstance(r[2],str) and len(r[2])==5 and r[5] not in ('.',None)]
    h=pd.DataFrame(rows,columns=['f','y','v']); O[k]=log100(h.pivot_table(index='f',columns='y',values='v'))
W=O[k]; i=g.index[g!=-1].intersection(W.index); r=es_cell(W.loc[i],g[i],cell[i],G0,PRE,POST,outer=play[i],minc=4); GG=list(r['G'])
ev=list(PRE)+list(POST); pp=len(PRE)
D={y:pd.DataFrame({f:(W.loc[f,[y+e for e in ev]]-W.loc[f,y-1]).values.astype(float) for f in i}).T for y in GG}
nev=i[g[i]==0]; byp={q:[f for f in nev if play[f]==q and np.isfinite(D[GG[0]].loc[f]).all()] for q in play[i].unique()}
bar={y:{q:D[y].loc[[f for f in byp[q] if np.isfinite(D[y].loc[f]).all()]].mean().values for q in byp if byp[q]} for y in GG}
tr={y:[f for f in i if g[f]==y and np.isfinite(D[y].loc[f]).all() and play[f] in bar[y]] for y in GG}
def est(sel,c=3):
    w=np.array([len(sel[y]) for y in GG],float); b=np.array([np.mean([D[y].loc[f].values-bar[y][play[f]] for f in sel[y]],0) for y in GG])
    mp=abs(b[:,:pp]).max(1); th=b[:,pp:].mean(1); A=w@th/w.sum(); u=mp<=c; L=w[u]@th[u]/w[u].sum() if u.any() else np.nan; return A,L,A-L
act=est(tr); rng=np.random.default_rng(7); P=[]
for _ in range(int(sys.argv[2])):
    s={y:[byp[play[f]][rng.integers(len(byp[play[f]]))] for f in tr[y]] for y in GG}; P.append(est(s))
P=np.array(P); x0=hybrid(r,3.)
kf=P[:,0].std()/x0['sA']; print(k,'actual ATT %.2f LATT %.2f gap %.2f'%act,'| placebo sd ATT %.2f (nominal se %.2f) LATT %.2f (%.2f) gap %.2f (%.2f) -> scale k=%.2f'%(P[:,0].std(),x0['sA'],np.nanstd(P[:,1]),x0['se'],np.nanstd(P[:,2]),x0['sgap'],kf))
pv=[np.nanmean(abs(P[:,j]-np.nanmean(P[:,j]))>=abs(act[j]-np.nanmean(P[:,j]))) for j in range(3)]; print('   placebo p ATT %.4f LATT %.4f gap %.4f'%tuple(pv),'draws',len(P))
rs=dict(r); rs['U']=r['U']*kf; out={'k':kf,'placebo_p':pv,'H':{}}
for c in (1,2,3,4,5):
    x=hybrid(rs,float(c),Ms=(0.,float(c)))
    if x is None: continue
    Mz=max(0,x['lo']) if x['LATT']>0 else max(0,-x['hi']); Ma=max(0,x['ATT']-x['hi']) if x['ATT']>x['LATT'] else max(0,x['lo']-x['ATT'])
    out['H'][c]=dict(keep=x['keep'],LATT=x['LATT'],se=x['se'],gap=x['gap'],sgap=x['sgap'],sA=x['sA'],adj=(x['lo'],x['hi']),adjM=x['ci'][float(c)],naive=(x['LATT']-1.96*x['se']-c,x['LATT']+1.96*x['se']+c),Mz=Mz,Ma=Ma)
    print('   scaled c=%d keep %s LATT %.2f (%.2f) ATT se %.2f gap %.2f (%.2f) adj [%.2f,%.2f] M=c [%.2f,%.2f] naive M=c [%.2f,%.2f] M* zero %.2f M* ATT %.2f'%(c,x['keep'],x['LATT'],x['se'],x['sA'],x['gap'],x['sgap'],x['lo'],x['hi'],*x['ci'][float(c)],*out['H'][c]['naive'],Mz,Ma))
lo=[hybrid(r,3.,drop=(y,)) for y in GG]; lo=[(y,z['ATT'],z['LATT']) for y,z in zip(GG,lo) if z]; print('   leave one out c=3',[(y,round(a,2),round(l,2)) for y,a,l in lo])
json.dump(out,open(OUT+f'calibrated_{k.replace(" ","_")}.json','w'),default=float,indent=1)
