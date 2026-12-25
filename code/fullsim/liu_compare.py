"""Appendix comparison with Liu's cohort-level bounds (arXiv 2509.01829v3). Designs A and B of Table 1 and the shale application.
Smoothness, post-treatment only (his recommended form): each cohort's last pre-treatment slope is extrapolated and may change by up to M a
period. For an average over H periods this is the estimate theta - k1*slope with largest bias k2*M, k1=mean(1..H), k2=mean(s(s+1)/2),
and the interval of equation (8). Relative magnitudes: each post change at most Mbar times the cohort's largest pre change. His union has
8^G components with four pre changes, so it cannot be computed here. Plug-in version: theta +- (Mbar*k1*mean largest change + 1.96 se).
usage: liu_compare.py R"""
import sys,numpy as np
from lib import *
def ks(H): s=np.arange(1,H+1); return s.mean(),(s*(s+1)/2).mean()
def cohort_sd(b,p,w,V_of,Ms):
    """b (...,G,K); weights w; V_of(contrast G x K)->variance"""
    G,K=b.shape[-2:]; k1,k2=ks(K-p); l=np.r_[np.zeros(p),np.full(K-p,1/(K-p))]; l[p-1]+=k1          # slope = 0 - beta(-2)
    C=w[:,None]*l; x=np.einsum('...ge,ge->...',b,C); s=np.sqrt(V_of(C)); return {M:(x-cvf(k2*M/s)*s,x+cvf(k2*M/s)*s) for M in Ms}
def cohort_rm(b,p,w,V_of,Ms):
    G,K=b.shape[-2:]; k1,_=ks(K-p); l=np.r_[np.zeros(p),np.full(K-p,1/(K-p))]; C=w[:,None]*l; x=np.einsum('...ge,ge->...',b,C); s=np.sqrt(V_of(C))
    d=np.abs(np.diff(np.concatenate([b[...,:p],np.zeros(b.shape[:-1]+(1,))],-1),axis=-1)).max(-1)@w; return {m:(x-m*k1*d-Z95*s,x+m*k1*d+Z95*s) for m in Ms}
if __name__=='__main__':
    R=int(sys.argv[1]); G,P,sl=12,4,.10; e=np.r_[-5:-1,0:4]; w=np.full(G,1/G)
    for sg in (.03,.05,.10,.15):
        S=sg**2*.5**abs(np.subtract.outer(np.arange(8),np.arange(8))); L=np.linalg.cholesky(S); V=lambda C:np.einsum('ge,ef,gf->',C,S,C)
        for nm in 'AB':
            d=np.zeros((G,8)); t=sl*(e+1); d[6:9]=t; d[9:]=-t; d[9:,P:]=0
            if nm=='B': d[:6,P:]=.10
            B=d+np.r_[np.zeros(P),np.ones(4)]+np.random.default_rng(5).standard_normal((R,G,8))@L.T
            for lab,I in (('SD',cohort_sd(B,P,w,V,(0,.02,.05,.10))),('RM',cohort_rm(B,P,w,V,(0,.5,1)))):
                for m,(lo,hi) in I.items(): print(sg,nm,lab,m,'cov %.1f median length %.3f'%row(lo,hi,1.)[:2],flush=True)
