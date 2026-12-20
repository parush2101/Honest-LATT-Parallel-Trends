"""Joint placebo for the shale cohorts (2026-12-20). Nine fake cohorts are drawn from never-treated counties with the real cohorts' state structure
(same number of states and counties per state, states drawn at random, no county used twice). No fake cohort has a treatment, so this shows how
large cohort pre-trends get from ordinary state price cycles, and how often the state-clustered tests reject when they should not. Run from application/."""
import io,contextlib,sys
src=open('housing/state_resampling.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(src[:src.index("def cov(kind")])
from collections import Counter,defaultdict
wa=nn/nn.sum(); NTi=np.where(on==0)[0]; cnts=[sorted(Counter(sid[on==g]).values(),reverse=True) for g in G]; Xp=X[:,:,:p]
sC0=np.array([[Xp[j][(sid==s)&(on==0)].sum(0) for s in range(NS)] for j in range(n)]); nC0=nC.copy()
def stats(sT,mT,sC,mC):
    """b = cohort pre-trends; jackknife by state; returns summaries"""
    f=lambda a,m,c,k:a/m[:,None]-c/k
    TT,MT,CC,KC=sT.sum(1),mT.sum(1),sC.sum(1),mC.sum(); b=f(TT,MT,CC,KC)
    J=np.array([f(TT-sT[:,s],MT-mT[:,s],CC-sC[:,s],KC-mC[s]) for s in range(NS)]); J-=J.mean(0); fac=np.sqrt((NS-1)/NS)
    se=np.sqrt((J**2).sum(0))*fac; pb=wa@b; PJ=np.einsum('g,sge->se',wa,J); h=b-pb; sh=np.sqrt(((J-PJ[:,None])**2).sum(0))*fac
    return dict(maxpool=abs(pb).max(),dropped=(abs(b).max(1)>C).sum(),spread=np.sqrt((wa[:,None]*h**2).sum(0)).max(),supt=(abs(b)/se).max(),het=(abs(h)/sh).max(),tg=(abs(b)/se).max(1))
obs=stats(sumT[:,:,:p],nT,sC0,nC0); rng=np.random.default_rng(11); byS=defaultdict(list)
for i in NTi: byS[sid[i]].append(i)
R=[]
while len(R)<3000:
    free={s:list(rng.permutation(v)) for s,v in byS.items()}; sT=np.zeros((n,NS,p)); mT=np.zeros((n,NS)); sC,mC=sC0.copy(),nC0.astype(float).copy(); good=True
    for j in rng.permutation(n):
        used=set()
        for c in cnts[j]:
            cand=[s for s in free if len(free[s])>=c+5 and s not in used]
            if not cand: good=False; break
            s=cand[rng.integers(len(cand))]; used.add(s); ii=[free[s].pop() for _ in range(c)]; sT[j,s]=Xp[j][ii].sum(0); mT[j,s]=c
            for jj in range(n): sC[jj,s]-=Xp[jj][ii].sum(0)
            mC[s]-=c
        if not good: break
    if good: R.append(stats(sT,mT,sC,mC))
for k,nm in (('dropped','cohorts past the 3-point cutoff'),('spread','spread of cohort pre-trends around the pooled one (log pts)'),('het','cohorts-differ t statistic'),('supt','all-flat t statistic')):
    v=np.array([r[k] for r in R],float); u=100 if k=='spread' else 1; print(f"{nm}: observed {u*obs[k]:.1f} | placebo median {u*np.median(v):.1f}, 95th {u*np.quantile(v,.95):.1f} | share at least as large {np.mean(v>=obs[k]-1e-12):.3f}")
mp_=np.array([r['maxpool'] for r in R]); dr=np.array([r['dropped'] for r in R]); print('pooled max: observed %.1f, placebo median %.1f'%(100*obs['maxpool'],100*np.median(mp_)),'| share with pooled max <= 1 and >= 6 cohorts dropped: %.3f'%np.mean((mp_<=.01)&(dr>=6)),'| among placebos with pooled max <= 1, share with >= 6 dropped: %.2f (n=%d)'%(np.mean(dr[mp_<=.01]>=6),(mp_<=.01).sum()))
tg=np.array([r['tg'] for r in R]); print('placebo p by cohort from t statistic:',{g:round(float(np.mean(tg[:,j]>=obs['tg'][j])),3) for j,g in enumerate(G)})
