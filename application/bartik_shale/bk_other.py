from bk_ctrl import *
from scipy.stats import chi2
for k in ('income per head','wages per head','QCEW employment','population'):
    r=full(k)[1]; w=r['nn']/r['nn'].sum(); U=np.einsum('g,sge->se',w,r['U']); V=(U.T@U)[:4,:4]; b=(w@r['b'])[:4]; x=hybrid(r,3.)
    print(k,'pre',b.round(2),'Wald p %.3f max|t| %.2f'%(1-chi2.cdf(b@np.linalg.solve(V,b),4),(abs(b)/np.sqrt(np.diag(V))).max()),'ATT %.2f (%.2f)'%(x['ATT'],x['sA']),'LATT %.2f (%.2f) gap se %.4f'%(x['LATT'],x['se'],x['sgap']) if x else '')
