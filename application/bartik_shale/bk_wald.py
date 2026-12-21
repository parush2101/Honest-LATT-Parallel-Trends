from bk2 import *
import sys,openpyxl
from scipy.stats import chi2
k=sys.argv[1]
if k=='county HPI':
    rows=[(r[2],int(r[3]),float(r[5])) for i,r in enumerate(openpyxl.load_workbook(R6+'../../honest-latt-sim/application/housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)) if i>6 and isinstance(r[2],str) and len(r[2])==5 and r[5] not in ('.',None)]
    h=pd.DataFrame(rows,columns=['f','y','v']); O[k]=log100(h.pivot_table(index='f',columns='y',values='v'))
W=O[k]; i=g.index[g!=-1].intersection(W.index); gi=g[i]
def wald(gg):
    r=es_cell(W.loc[i],gg,cell[i],G0,PRE,POST,outer=play[i],minc=4)
    if r is None: return np.nan,np.nan
    b,U,nn,pp=r['b'],r['U'],r['nn'].astype(float),r['p']; w=nn/nn.sum(); pool=w@b; Up=np.einsum('g,sge->se',w,U); V=Up.T@Up
    s=pool[:pp]@np.linalg.solve(V[:pp,:pp],pool[:pp]); th=b[:,pp:].mean(1); A=w@th; sA=np.sqrt((Up[:,pp:].mean(1)**2).sum())
    return 1-chi2.cdf(s,pp),A/sA
a=wald(gi); rng=np.random.default_rng(int(sys.argv[2])); P=[]
nev=gi[gi==0].index; pl=play[nev]
for _ in range(int(sys.argv[3])):
    fake=pd.Series(0,nev)
    for f in gi.index[gi>0]:
        q=nev[(pl==play[f]).values]; q=q[fake[q]==0]
        if len(q): fake[rng.choice(q)]=gi[f]
    P.append(wald(fake))
P=np.array(P); print(k,'actual Wald p %.4f t %.1f'%a,'| placebo: share Wald p<.05 %.2f, calibrated p %.3f, |t|>1.96 share %.2f'%(np.nanmean(P[:,0]<.05),np.nanmean(P[:,0]<=a[0]),np.nanmean(abs(P[:,1])>1.96)))
