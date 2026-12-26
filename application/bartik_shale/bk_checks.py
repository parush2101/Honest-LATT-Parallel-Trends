"""Checks reported in Sections 6.2-6.4: interval valid for any choice of cohorts, coverage given the kept set, pooled trend corrections.
Also saves the cohort coefficients, their covariance matrix and the cohort sizes."""
from bk_ctrl import *
import lib; from scipy.stats import norm
OUT=R6+'../../honest-latt-sim/application/bartik_shale/'
r=full('population')[1]; b,U,nn,p,G=r['b'],r['U'],r['nn'].astype(float),r['p'],np.array(r['G']); n=len(nn); Up=U[:,:,p:].mean(2); V=Up.T@Up; th=b[:,p:].mean(1); w=nn/nn.sum(); m=abs(b[:,:p]).max(1)
F=U.reshape(len(U),-1); lab=[f'{y}:{e}' for y in G for e in list(PRE)+list(POST)]
pd.DataFrame(b,index=pd.Index(G,name='cohort'),columns=list(PRE)+list(POST)).assign(counties=nn.astype(int)).to_csv(OUT+'cohort_coefficients.csv'); pd.DataFrame(F.T@F,lab,lab).to_csv(OUT+'cohort_covariance.csv')
E=lib.setmat(n)*nn; E/=E.sum(1,keepdims=True); q95,qg=lib.maxt_cov(V,np.random.default_rng(1).standard_normal((200000,n)),E); print('q_alpha %.2f q_gamma %.2f cutoff probability %.4f'%(q95,qg,2*norm.sf(qg)/lib.BE))
for c in (1,1.5,2,3,4,5,7): e=np.where(m<=c,nn,0)/nn[m<=c].sum(); x,s=e@th,np.sqrt(e@V@e); print('any choice, c =',c,'%.2f [%.2f, %.2f]'%(x,x-q95*s,x+q95*s))
def cov(viol,R=20000,c=3.):
    B=b+(np.random.default_rng(3).standard_normal((R,len(U)))@F).reshape(R,n,-1); pre,T=B[:,:,:p],B[:,:,p:].mean(2); S=abs(pre).max(2)<=c; ok=S.any(1); W=S*nn; W=W/np.maximum(W.sum(1,keepdims=True),1); x=(W*T).sum(1); sd=np.sqrt(np.einsum('ri,ij,rj->r',W,V,W)); K=np.einsum('sge,sr->rge',U[:,:,:p],Up@W.T)/np.maximum(sd,1e-9)[:,None,None]**2
    l,h=lib.invert(x[ok],sd[ok],*lib.truncation(pre[ok],K[ok],x[ok],S[ok],c),lib.AL2,qg); t=(W[ok]*(th-np.where(G==2005,viol,0.))).sum(1); k=(l<=t)&(t<=h); same=(S[ok]==(m<=c)).all(1); return k.mean(),k[same].mean(),same.mean()
for v in (0,10): print('2005 violation',v,'coverage, coverage given kept set, probability of kept set',np.round(cov(v),3))
z=w@b; x=np.array(PRE)+1; print('pooled less linear trend %.2f, less last slope %.2f'%(z[p:].mean()-3*np.polyfit(np.r_[x,0],np.r_[z[:p],0],1)[0],z[p:].mean()+3*z[p-1]))
