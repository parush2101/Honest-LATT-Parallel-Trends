"""Are the dropped shale cohorts' pre-trends real, or noise? (ReStat R1 pt 5, R2 pt 3)
Run from application/:  python3 housing/noise_check.py     Data build mirrors fracking_figure.py."""
import csv, math, numpy as np, openpyxl
from collections import defaultdict, Counter
from scipy import stats
rng=np.random.default_rng(20261220)
YRS=list(range(2000,2012)); onset={}; decline=set()
for r in csv.DictReader(open('shale/usda_oilgas_2000_2011.csv')):
    f=r['FIPS'].zfill(5)
    if r['oil_gas_change_group']=='H_Decline': decline.add(f)
    if r['oil_gas_change_group']!='H_Growth': continue
    s=lambda p:[float(r[f'{p}{y}'] or 0) for y in YRS]
    o,g=s('oil'),s('gas'); boe=[a+b/6 for a,b in zip(o,g)]
    base=sum(boe[:3])/3; thr=base+.25*(max(boe)-base)
    for i,y in enumerate(YRS):
        if boe[i]>=thr and boe[i]>base: onset[f]=y; break
hpi=defaultdict(dict)
for i,r in enumerate(openpyxl.load_workbook('housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)):
    if i<7: continue
    f=r[2]
    if not(isinstance(f,str) and len(f)==5 and f.isdigit()): continue
    try: y=int(r[3]); v=float(r[7])
    except: continue
    if v>0: hpi[f][y]=math.log(v)
PY=list(range(1998,2020)); fl=[f for f in hpi if f not in decline and all(y in hpi[f] for y in PY)]
Y=np.array([[hpi[f][y] for y in PY] for f in fl]); on=np.array([onset.get(f,0) for f in fl]); st=np.array([f[:2] for f in fl])
coh=[g for g in range(2003,2012) if (on==g).any()]; NT=on==0; ix=lambda y:y-1998
PRE=[-5,-4,-3,-2]; POST=[1,2,3,4]; C=.03
def D(m,g,ev): return Y[m][:,[ix(g+e) for e in ev]]-Y[m][:,[ix(g-1)]]
def cov_iid(X): return np.cov(X,rowvar=False)/len(X)
def cov_cl(X,s):
    R=X-X.mean(0); u=np.unique(s); S=np.array([R[s==k].sum(0) for k in u]); G=len(u)
    return S.T@S/len(X)**2*G/(G-1)
print("counties",len(fl),"never-treated",NT.sum(),"NT states",len(set(st[NT])))
print("\n[1] PRE-TRENDS BY COHORT (log points). county = independent counties; state = clustered by state")
print(" g   n  st  top-state%  max|b|  kept |  max|t| county  Hotelling p | slope/yr  t_state  p_state | 95% CI width at e=-5")
est={};V={};P={}
for g in coh:
    m=on==g; X=D(m,g,PRE); X0=D(NT,g,PRE); b=X.mean(0)-X0.mean(0); n=len(X)
    Vi=cov_iid(X)+cov_iid(X0); est[g]=b; V[g]=Vi
    T2=b@np.linalg.solve(Vi,b); F=T2*(n-4)/(4*(n-1)); p=stats.f.sf(F,4,n-4); P[g]=p
    k=np.array(PRE+[-1.]); w=(k-k.mean())/((k-k.mean())**2).sum(); w=w[:4]
    Gs=len(set(st[m])); Vc=cov_cl(X,st[m])+cov_cl(X0,st[NT]); sl=w@b; ts=sl/math.sqrt(w@Vc@w); ps=2*stats.t.sf(abs(ts),Gs-1)
    c=Counter(st[m]); 
    print(f"{g} {n:3d} {Gs:3d}  {100*max(c.values())/n:6.0f}     {100*abs(b).max():6.1f}  {'yes' if abs(b).max()<=C else 'no ':3} | {max(abs(b)/np.sqrt(np.diag(Vi))):8.1f}      {p:10.4f} | {100*sl:6.2f}   {ts:6.1f}  {ps:8.4f} | +-{196*math.sqrt(Vi[0,0]):.1f}")
o=sorted(P,key=P.get); hol={};mx=0
for i,g in enumerate(o): mx=max(mx,min(1,(len(o)-i)*P[g])); hol[g]=mx
print("Holm-adjusted p:",{g:round(hol[g],4) for g in coh})
print("\n[2] IF EVERY COHORT'S TRUE PRE-TREND WERE ZERO: chance noise alone pushes it past 3 log points")
dr=np.array([np.abs(rng.multivariate_normal(np.zeros(4),V[g],200000)).max(1)>C for g in coh])
for g,d in zip(coh,dr): print(f"  {g}: {d.mean():.2f}")
k=dr.sum(0); print(f"  expected number dropped {k.mean():.1f} of 9 (actual 6);  Pr(>=6 dropped)={np.mean(k>=6):.3f}")
print("  chance of a max at least as large as observed:",{g:round(float(np.mean(np.abs(rng.multivariate_normal(np.zeros(4),V[g],200000)).max(1)>=abs(est[g]).max())),3) for g in coh})
print("\n[3] PLACEBO: fake cohorts from never-treated counties, same number of states and counties per state")
nts=defaultdict(list)
for i in np.where(NT)[0]: nts[st[i]].append(i)
for g in coh:
    cnt=sorted(Counter(st[on==g]).values(),reverse=True); A=D(NT,g,PRE).mean(0); out=[]
    full={s:Y[v][:,[ix(g+e) for e in PRE]]-Y[v][:,[ix(g-1)]] for s,v in nts.items()}
    for _ in range(4000):
        used=set(); S=0
        for c in cnt:
            cand=[s for s in full if len(full[s])>=c and s not in used]; s=cand[rng.integers(len(cand))]; used.add(s)
            S=S+full[s][rng.choice(len(full[s]),c,replace=False)].sum(0)
        out.append(abs(S/sum(cnt)-A).max())
    out=np.array(out); print(f"  {g}: observed {100*abs(est[g]).max():5.1f}  placebo median {100*np.median(out):5.1f}  95th {100*np.quantile(out,.95):5.1f}  p={np.mean(out>=abs(est[g]).max()):.3f}  placebo dropped at c=3: {np.mean(out>C):.2f}")
print("\n[4] CALENDAR TIME: all treated counties minus never-treated, log points rel. 1998 (not-yet-treated counties only)")
for y in range(1998,2011):
    m=on>y; print(f"  {y}: {100*((Y[m,ix(y)]-Y[m,0]).mean()-(Y[NT,ix(y)]-Y[NT,0]).mean()):6.1f}  (n={m.sum()})",end="")
    L=on>=2011; print(f"   2011 cohort only {100*((Y[L,ix(y)]-Y[L,0]).mean()-(Y[NT,ix(y)]-Y[NT,0]).mean()):6.1f}")
print("\n[5] SWITCH CONTROLS: max|pre| using later-treated counties (onset>g) instead of never-treated; and same-state never-treated")
def same_state(g,ev):
    m=np.where(on==g)[0]; R=[];K=0
    for i in m:
        c=np.where(NT&(st==st[i]))[0]
        if len(c)<3: K+=1; continue
        d=lambda j:Y[j][...,[ix(g+e) for e in ev]]-Y[j][...,[ix(g-1)]]
        R.append(d(i)-d(c).mean(0))
    return np.array(R),K
for g in coh:
    l=on>g; a="   n/a" if l.sum()<10 else f"{100*abs(D(on==g,g,PRE).mean(0)-D(l,g,PRE).mean(0)).max():6.1f}"
    R,K=same_state(g,PRE); RP,_=same_state(g,POST); ef=100*(D(on==g,g,POST).mean()-D(NT,g,POST).mean())
    b=R.mean(0); n=len(R); Vr=cov_iid(R); p=stats.f.sf(b@np.linalg.solve(Vr,b)*(n-4)/(4*(n-1)),4,n-4) if n>5 else np.nan
    print(f"  {g}: never-treated {100*abs(est[g]).max():5.1f} | later-treated {a} | same-state never-treated {100*abs(b).max():5.1f} (p={p:.3f}, {K} counties lost) | post effect: baseline {ef:5.1f}, same-state {100*RP.mean():5.1f}")
w=np.array([(on==g).sum() for g in coh])
bp=[100*(D(on==g,g,POST).mean()-D(NT,g,POST).mean()) for g in coh]; ss=[same_state(g,POST)[0] for g in coh]; pr=[same_state(g,PRE)[0] for g in coh]
print(f"  ATT baseline {np.average(bp,weights=w):.1f};  ATT same-state {100*np.concatenate([x.mean(1) for x in ss]).mean():.1f}")
kk=[i for i,g in enumerate(coh) if abs(est[g]).max()<=C]; print(f"  LATT baseline {np.average(np.array(bp)[kk],weights=w[kk]):.1f};  same cohorts, same-state {100*np.concatenate([ss[i].mean(1) for i in kk]).mean():.1f}")
k2=[i for i in range(len(coh)) if abs(pr[i].mean(0)).max()<=C]; print("  kept at c=3 under same-state controls:",[coh[i] for i in k2], f"LATT {100*np.concatenate([ss[i].mean(1) for i in k2]).mean():.1f}" if k2 else "")
print("\n[6] UNCERTAINTY, same-state comparison (log points); bootstrap of whole states, 2000 draws")
S=sorted(set(st[on>0])); rows={}
for s in S:
    c=np.where(NT&(st==s))[0]
    rows[s]=[(g,(D(np.array([i]),g,POST)-D(c,g,POST).mean(0)).mean(),(D(np.array([i]),g,POST)-D(NT,g,POST).mean(0)).mean()) for i in np.where((on>0)&(st==s))[0] for g in [on[i]] if 2003<=g<=2011 and len(c)>=3]
def summ(keys):
    a=np.array([r for s in keys for r in rows[s]]); e=a[:,0]<=2005
    return [a[:,2].mean(),a[:,1].mean(),a[e,2].mean(),a[e,1].mean()] if e.any() else [np.nan]*4
pt=np.array(summ(S)); bs=np.array([summ(list(rng.choice(S,len(S)))) for _ in range(2000)])
for n,p,s,l,h in zip(["ATT never-treated","ATT same-state","LATT 2003-05 never-treated","LATT 2003-05 same-state"],pt,np.nanstd(bs,0),*np.nanpercentile(bs,[2.5,97.5],0)): print(f"  {n:28s} {100*p:5.1f} (se {100*s:.1f})  [{100*l:.1f}, {100*h:.1f}]")
print("  treated states:",len(S))
