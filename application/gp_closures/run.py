"""GP closures: cohort pre-trends, pooled ATT, LATT and selection-adjusted interval. Rules in PROTOCOL.md.
Run from application/ with the path of gp_patient_survey_panel.parquet:  python3 gp_closures/run.py PATH"""
import sys,numpy as np,pandas as pd
sys.path.insert(0,'../code/fullsim'); from lib import *
P=pd.read_parquet(sys.argv[1]); P['g']=P.gvar.where(P.gvar<2100,0).astype(int)
Yv={'A':'positive_overall_experience_with_gp_practice','B':'negative_overall_experience_making_an_appointment'}
P=P.dropna(subset=list(Yv.values())+['oslaua']); assert not P.duplicated(['practice_code','year']).any()
W={k:P.pivot(index='practice_code',columns='year',values=v)*100 for k,v in Yv.items()}
info=P.sort_values('year').groupby('practice_code').agg(g=('g','first'),la=('oslaua','first'),ng=('g','nunique'),nl=('oslaua','nunique')).loc[W['A'].index]
f=lambda v:f'{v:+.2f}'
def analyse(k,G=range(2016,2021),PRE=(-4,-3,-2),POST=(1,2,3),same=False,bal=True,cs=(1.,),M=1.,lab='',full=False,unit='la'):
    G=list(G); ev=list(PRE)+list(POST); p,K,n=len(PRE),len(ev),len(G); Y=W[k]
    use=Y.notna().all(axis=1) if bal else pd.Series(True,Y.index); Y=Y[use]; I=info[use]; g=I.g.values; la=I.la.values
    X=np.array([Y[[c+e for e in ev]].values-Y[[c-1]].values for c in G]); ok=~np.isnan(X).any(2); X=np.where(ok[:,:,None],X,0)
    c_=la if unit=='la' else np.arange(len(g)); u,s=np.unique(c_,return_inverse=True); NS=len(u); lu,ls=np.unique(la,return_inverse=True)
    S=lambda v,idx,N:np.array([np.bincount(idx,v[:,q],N) for q in range(v.shape[1])]).T
    sC=np.array([S(X[j]*((g==0)&ok[j])[:,None],s,NS) for j in range(n)]); nC=np.array([np.bincount(s,(g==0)&ok[j],NS) for j in range(n)])
    if same: # each treated practice against never-treated practices of its own authority
        D=[]
        for j in range(n):
            m=S(X[j]*((g==0)&ok[j])[:,None],ls,len(lu)); q=np.bincount(ls,(g==0)&ok[j],len(lu)); ok[j]&=(q[ls]>=3)|(g==0); D.append(X[j]-(m/np.maximum(q,1)[:,None])[ls])
    else: D=X
    sT=np.array([S(D[j]*((g==c)&ok[j])[:,None],s,NS) for j,c in enumerate(G)]); nT=np.array([np.bincount(s,(g==c)&ok[j],NS) for j,c in enumerate(G)]); nn=nT.sum(1)
    def est(a,m,c,q): return a/m[:,None]-(0 if same else c/q[:,None])
    b=est(sT.sum(1),nn,sC.sum(1),nC.sum(1)); T=np.array([est(sT.sum(1)-sT[:,i],nn-nT[:,i],sC.sum(1)-sC[:,i],nC.sum(1)-nC[:,i]).ravel() for i in range(NS)])
    U=np.sqrt((NS-1)/NS)*(T-T.mean(0)); V=U.T@U; L=np.zeros((n,n*K))
    for j in range(n): L[j,j*K+p:(j+1)*K]=1/(K-p)
    th=b[:,p:].mean(1); Vt=L@V@L.T; mp=abs(b[:,:p]).max(1); wa=nn/nn.sum(); A=wa@th; sA=np.sqrt(wa@Vt@wa)
    xi=np.random.default_rng(3).choice([-1.,1.],(10000,NS)); Pd=(xi@U).reshape(-1,n,K); pw=wa@b; Pw=np.einsum('g,bge->be',wa,Pd)
    def sup(e,d): sd=d.std(0); return np.mean((abs(d)/sd).reshape(len(d),-1).max(1)>=(abs(e)/sd).max())
    pf,ph=sup(pw[:p],Pw[:,:p]),sup(b[:,:p]-pw[:p],(Pd-Pw[:,None])[:,:,:p]); he=sup(th-A,(Pd@np.r_[np.zeros(p),np.ones(K-p)/(K-p)]-(Pw[:,p:].mean(1))[:,None]))
    print(f"\n[{k}] {lab}: treated {nn.tolist()} never {int(nC.sum(1)[0])} clusters {NS} | pooled pre {[f(v) for v in pw[:p]]} flat p={pf:.3f}, cohorts differ p={ph:.3f} | ATT {f(A)} (se {sA:.2f}), effects differ p={he:.3f}")
    if full:
        sd=np.sqrt(np.diag(V)).reshape(n,K); print('   pooled post',[f(v) for v in pw[p:]],'se',np.round(Pw[:,p:].std(0),2))
        for j,c in enumerate(G): print(f"   {c} n={nn[j]}: pre",' '.join(f"{f(v)}({z:.2f})" for v,z in zip(b[j,:p],sd[j,:p])),f"max {mp[j]:.2f} p={sup(b[j,:p],Pd[:,j,:p]):.3f} | effect {f(th[j])} ({Vt[j,j]**.5:.2f})")
    Z=np.random.default_rng(1).standard_normal((20000,n)); E=setmat(n)*nn; e2,Q=np.linalg.eigh(Vt); XZ=Z@(Q*np.sqrt(np.maximum(e2,0))).T
    q=np.quantile((abs(XZ@(E/np.sqrt(np.einsum('si,ij,sj->s',E,Vt,E))[:,None]).T)).max(1),1-BE)
    for c in cs:
        sel=mp<=c
        if not sel.any(): print(f'   c={c}: none kept'); continue
        w=np.where(sel,nn,0)/nn[sel].sum(); x=w@th; se=np.sqrt(w@Vt@w); d=wa-w; sD=np.sqrt(max(d@Vt@d,0)); kk=(V@(w@L)).reshape(n,K)[:,:p]/se**2
        a,bb=truncation(b[None,:,:p],kk[None],np.array([x]),sel[None],c); l,h=invert(np.array([x]),np.array([se]),a,bb,AL2,q); l,h=l[0],h[0]
        print(f"   c={c} keeps {[z for z,t in zip(G,sel) if t]} n={int(nn[sel].sum())} LATT {f(x)} (se {se:.2f}), ATT-LATT {f(A-x)} (se {sD:.2f}) | usual [{f(x-1.96*se)},{f(x+1.96*se)}] adjusted [{f(l)},{f(h)}] with M={M:g} [{f(l-M)},{f(h+M)}]")
if __name__=='__main__':
    b=W['A'].notna().all(axis=1); print('practices',len(info),'balanced',int(b.sum()),'| cohort constant',bool((info.ng==1).all()),'| authority constant',bool((info.nl==1).all()))
    CC=(1.,.5,.75,1.5,2.)
    for k in 'AB':
        analyse(k,lab='main',full=True,cs=CC); analyse(k,lab='practices as independent units',unit='gp'); analyse(k,same=True,lab='same local authority',full=True)
        analyse(k,G=range(2017,2021),PRE=(-5,-4,-3,-2),lab='pre -5 to -2'); analyse(k,G=range(2016,2022),POST=(1,2),lab='post 1-2, cohorts to 2021'); analyse(k,bal=False,lab='unbalanced')
