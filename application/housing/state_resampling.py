"""Shale interval when whole states, not single counties, are the sampling unit (2026-12-20).
Run from application/:  python3 housing/state_resampling.py    Same estimator, rule and hybrid interval as the paper. Only the covariance changes.
county = independent counties (analytic, checks the paper). jack = leave-one-state-out jackknife. boot = states drawn with replacement."""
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

import sys; sys.path.insert(0,'../code/fullsim')
from lib import *
G=list(range(2003,2012)); PRE=[-5,-4,-3,-2]; POST=[1,2,3,4]; ev=PRE+POST; p,K,n=4,8,9; C=.03
nn=np.array([(on==g).sum() for g in G]); S=sorted(set(st)); sid=np.searchsorted(S,st); NS=len(S)
X=np.array([Y[:,[g+e-1998 for e in ev]]-Y[:,[g-1-1998]] for g in G])      # cohort x county x event
sumC=np.array([[X[j][(sid==s)&(on==0)].sum(0) for s in range(NS)] for j in range(n)]); nC=np.array([((sid==s)&(on==0)).sum() for s in range(NS)])
sumT=np.array([[X[j][(sid==s)&(on==g)].sum(0) for s in range(NS)] for j,g in enumerate(G)]); nT=np.array([[((sid==s)&(on==g)).sum() for s in range(NS)] for g in G])
def est(w,same):
    """cohort x event estimates when state s has weight w[s]; same=True compares within state"""
    c=np.einsum('s,jse->je',w,sumC)/(w@nC); a=np.einsum('s,jse->je',w,sumT); m=(nT@w)[:,None]
    if not same: return a/m-c
    cm=sumC/np.maximum(nC,1)[None,:,None]; return (a-np.einsum('s,js,jse->je',w,nT,cm))/m
def cov(kind,same):
    if kind=='county':
        V=np.zeros((n*K,n*K)); c0=on==0; RC=np.concatenate([X[j][c0]-X[j][c0].mean(0) for j in range(n)],1); V+=RC.T@RC/c0.sum()**2
        for j,g in enumerate(G): R=X[j][on==g]; V[j*K:j*K+K,j*K:j*K+K]+=np.cov(R.T)/len(R)
        return V,None
    if kind=='jack':
        T=np.array([est(np.where(np.arange(NS)==s,0.,1.),same).ravel() for s in range(NS)]); U=np.sqrt((NS-1)/NS)*(T-T.mean(0)); return U.T@U,U
    r=np.random.default_rng(7); T=[]
    while len(T)<6000:
        w=np.bincount(r.integers(0,NS,NS),minlength=NS).astype(float)
        if (nT@w>0).all(): T.append(est(w,same).ravel())
    return np.cov(np.array(T).T),None
def analyse(same,kind,c=C,force=None,Mlist=(0.,.03)):
    b=est(np.ones(NS),same); V,U=cov(kind,same); th=b[:,p:].mean(1); mp=abs(b[:,:p]).max(1); L=np.zeros((n,n*K))
    for j in range(n): L[j,j*K+p:(j+1)*K]=1/(K-p)
    Vt=L@V@L.T; Z=np.random.default_rng(1).standard_normal((20000,n)); E=setmat(n)*nn; w2,Q=np.linalg.eigh(Vt); XZ=Z@(Q*np.sqrt(np.maximum(w2,0))).T
    q=np.quantile((abs(XZ@(E/np.sqrt(np.einsum('si,ij,sj->s',E,Vt,E))[:,None]).T)).max(1),1-BE)
    sel=mp<=c; w=np.where(sel,nn,0)/nn[sel].sum(); x=w@th; se=np.sqrt(w@Vt@w); wa=nn/nn.sum(); A=wa@th; sA=np.sqrt(wa@Vt@wa); d=wa-w; sD=np.sqrt(d@Vt@d)
    k=(V@(w@L)).reshape(n,K)[:,:p]/se**2; a,bb=truncation(b[None,:,:p],k[None],np.array([x]),sel[None],c); l,h=invert(np.array([x]),np.array([se]),a,bb,AL2,q); l,h=l[0],h[0]
    f=lambda v:f'{100*v:+.1f}'
    print(f"{'same state' if same else 'all never  '} {kind:6} | kept {[g for g,z in zip(G,sel) if z]} | ATT {f(A)} (se {100*sA:.1f}) LATT {f(x)} (se {100*se:.1f}) ATT-LATT {f(A-x)} (se {100*sD:.1f}, t {(A-x)/sD:.1f}) | usual [{f(x-1.96*se)},{f(x+1.96*se)}] adjusted [{f(l)},{f(h)}] with M=3 [{f(l-.03)},{f(h+.03)}] | ATT excluded for M below {100*(A-h):.1f}")
    if U is not None:
        r=np.random.default_rng(3); xi=r.choice([-1.,1.],(20000,NS)); P=(xi@U).reshape(-1,n,K)[:,:,:p]; pw=wa@b[:,:p]; Pw=np.einsum('g,bge->be',wa,P)
        sup=lambda e,D:np.mean((abs(D)/D.std(0)).reshape(len(D),-1).max(1)>=(abs(e)/D.std(0)).max())
        print(f"     pre-trend tests by state: pooled flat p={sup(pw,Pw):.3f}; cohorts all flat p={sup(b[:,:p],P):.3f}; cohorts equal to pooled p={sup(b[:,:p]-pw,P-Pw[:,None]):.3f}; by cohort",{g:round(float(sup(b[j,:p],P[:,j])),3) for j,g in enumerate(G)})
    if U is not None: print("     distance from cutoff in s.e.:",{g:round(float((mp[j]-c)/np.sqrt(V[j*K+abs(b[j,:p]).argmax()]*0+np.diag(V))[j*K+abs(b[j,:p]).argmax()]),1) for j,g in enumerate(G)})
print('states',NS,'treated states',int((nT.sum(0)>0).sum()),'states with treated but <3 never-treated',int(((nT.sum(0)>0)&(nC<3)).sum()))
for same in (False,True):
    for kind in (('county','jack','boot') if not same else ('jack','boot')): analyse(same,kind)
print('other cutoffs, jackknife')
for same in (False,True):
    for c in (.02,.025,.035,.045): print(f'c={100*c:.1f}',end=' '); analyse(same,'jack',c)
