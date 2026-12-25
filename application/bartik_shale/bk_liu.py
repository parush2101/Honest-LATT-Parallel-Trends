"""Liu cohort-level bounds for the shale application (closed form and plug-in, see code/fullsim/liu_compare.py). Also writes inputs for liu_package_check.R."""
from bk_ctrl import *
import os; os.makedirs("liu_in",exist_ok=True); import lib; from liu_compare import *
for k in ('population','county HPI'):
    r=full(k)[1]; b,U,nn,p=r['b'],r['U'],r['nn'].astype(float),r['p'];w=nn/nn.sum(); V=lambda C:((U*C).sum((1,2))**2).sum()
    print(k,'SD',{m:np.round(v,2).tolist() for m,v in cohort_sd(b,p,w,V,(0,.05,.1,.25,.5,1)).items()}); print('RM',{m:np.round(v,2).tolist() for m,v in cohort_rm(b,p,w,V,(0,.05,.1,.2,.5,1)).items()})
    n,K=b.shape; np.savetxt(f"liu_in/{k[:3]}_b.csv",b,delimiter=','); np.savetxt(f"liu_in/{k[:3]}_V.csv",np.einsum('sa,sb->ab',U.reshape(len(U),-1),U.reshape(len(U),-1)),delimiter=','); np.savetxt(f"liu_in/{k[:3]}_n.csv",np.c_[r['G'],nn],delimiter=',')
