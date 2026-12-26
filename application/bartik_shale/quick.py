"""Fast cohort event-study screen. W: unit x year outcome. g: cohort (0 = never). cl: one cluster label per unit, or a list of
label series (units linked to several clusters, e.g. both cities of a route). strata: compare within strata x year."""
import numpy as np,pandas as pd,scipy.sparse as sp
def es(W,g,cl,G,PRE,POST,base=-1,strata=None,nyt=False,bal=True,minn=20):
    W=W.sort_index(axis=1); g=g.reindex(W.index).fillna(0).astype(int); ev=list(PRE)+list(POST); keep=[]; IF=[]; b=[]; nn=[]
    cls=cl if isinstance(cl,list) else [cl]; codes=[c.reindex(W.index).astype(object).fillna("?").astype(str) for c in cls]; lev=pd.Index(sorted(set().union(*[set(c) for c in codes])))
    M=sum(sp.csr_matrix((np.ones(len(W)),(np.arange(len(W)),lev.get_indexer(c))),(len(W),len(lev))) for c in codes); M.data[:]=1
    st=None if strata is None else pd.factorize(strata.reindex(W.index).astype(object).fillna("?").astype(str))[0]
    for c in G:
        if any(c+e not in W.columns for e in ev+[base]): continue
        X=(W[[c+e for e in ev]].values-W[[c+base]].values).astype(float); ok=~np.isnan(X).any(1)
        C=((g.values==0)|((g.values>c+max(POST)) if nyt else False))&ok; T=(g.values==c)&ok
        if st is not None:
            k=st.max()+1; nC=np.bincount(st[C],minlength=k); T&=nC[st]>=2; nT=np.bincount(st[T],minlength=k)
            if T.sum()<minn: continue
            w=np.where(C,nT[st]/np.maximum(nC[st],1),0.)/T.sum()
            mc=np.array([np.bincount(st[C],X[C,q],k) for q in range(len(ev))]).T/np.maximum(nC,1)[:,None]; R=np.where(ok[:,None],X-mc[st],0)
            d=R[T].mean(0); inf=np.where(T[:,None],(R-d)/T.sum(),0)-w[:,None]*np.where(C[:,None],R,0)
        else:
            if T.sum()<minn or C.sum()<minn: continue
            mt,mc=X[T].mean(0),X[C].mean(0); d=mt-mc; inf=np.where(T[:,None],(X-mt)/T.sum(),0)-np.where(C[:,None],(X-mc)/C.sum(),0)
        b.append(d); IF.append(M.T@np.nan_to_num(inf)); nn.append(int(T.sum())); keep.append(c)
    if len(keep)<2: return None
    U=np.stack(IF,1); U=U*np.sqrt(len(U)/(len(U)-1)); return dict(G=keep,b=np.array(b),U=U,nn=np.array(nn),p=len(PRE),ev=ev,nc=len(lev))
import contextlib,io,os,sys
def screen(*a,**k):
    """full tables go to logs/<script>.txt, one line to the terminal"""
    f=io.StringIO()
    with contextlib.redirect_stdout(f): r=_screen(*a,**k)
    os.makedirs(LOG,exist_ok=True); open(f"{LOG}/{os.path.basename(sys.argv[0])[:-3]}.txt","a").write(f.getvalue())
    if r:
        z=[f"c={c}:{L:+.1f}({s:.1f}) d={D:+.1f}({q:.1f})" for c,L,s,D,q in r["cut"]]; hit="***" if abs(r["A"]/r["sA"])>2 and r["pf"]>.05 and r["ph"]<.05 else "   "
        print(f"{hit} {r['lab'][:62]:62s} n={r['n']}/{r['m']} ATT {r['A']:+.2f}({r['sA']:.2f}) flat {r['pf']:.3f} differ {r['ph']:.3f} | "+"; ".join(z))
    return r
LOG=os.path.join(os.path.dirname(os.path.abspath(__file__)),"logs")
def _screen(r,cs,lab='',full=True,B=5000,M=None):
    if r is None: print(f'\n## {lab}: fewer than two usable cohorts'); return None
    b,U,nn,p,G=r['b'],r['U'],r['nn'],r['p'],r['G']; n,K=b.shape; w=nn/nn.sum(); th=b[:,p:].mean(1); Ut=U[:,:,p:].mean(2)
    xi=np.random.default_rng(3).choice([-1.,1.],(B,len(U))); P=(xi@U.reshape(len(U),-1)).reshape(B,n,K); pw=w@b; Pw=np.einsum('g,bge->be',w,P)
    def sup(e,d): s=d.reshape(len(d),-1).std(0); s[s==0]=np.inf; return float(np.mean((abs(d.reshape(len(d),-1))/s).max(1)>=(abs(np.ravel(e))/s).max()))
    pf=sup(pw[:p],Pw[:,:p]); ph=sup(b[:,:p]-pw[:p],(P-Pw[:,None])[:,:,:p]); A=w@th; uA=Ut@w; sA=np.sqrt((uA**2).sum()); ef=sup(th-A,P[:,:,p:].mean(2)-Pw[:,p:].mean(1)[:,None])
    mp=abs(b[:,:p]).max(1); se=np.sqrt((U**2).sum(0)); print(f"\n## {lab}\nclusters {r['nc']} treated {nn.sum()} cohorts {n} | ATT {A:+.2f} ({sA:.2f}) t={A/sA:.1f} | pooled pre {np.round(pw[:p],2).tolist()} flat p={pf:.3f} | cohorts differ p={ph:.3f} | effects differ p={ef:.3f}")
    if full:
        for j,c in enumerate(G): print(f"  {c} n={nn[j]:4d} pre "+' '.join(f'{v:+.1f}({s:.1f})' for v,s in zip(b[j,:p],se[j,:p]))+f' | effect {th[j]:+.1f} ({np.sqrt((Ut[:,j]**2).sum()):.1f})')
    out=[]
    for c in cs:
        s=mp<=c
        if s.all() or not s.any(): print(f'  c={c}: keeps {int(s.sum())}/{n}'); continue
        v=np.where(s,nn,0)/nn[s].sum(); L=v@th; sL=np.sqrt(((Ut@v)**2).sum()); sD=np.sqrt(((Ut@(w-v))**2).sum()); out.append((c,L,sL,A-L,sD))
        print(f"  c={c}: keeps {[G[j] for j in range(n) if s[j]]} n={nn[s].sum()} LATT {L:+.2f} ({sL:.2f}) t={L/sL:.1f} | ATT-LATT {A-L:+.2f} ({sD:.2f}) t={(A-L)/sD:.1f}")
    return dict(lab=lab,n=int(nn.sum()),m=n,A=A,sA=sA,pf=pf,ph=ph,ef=ef,cut=out)
def es_cell(W,g,cell,G,PRE,POST,base=-1,outer=None,minc=10,maxshare=None,nyt=False,top=None):
    """Each treated cell (e.g. county) counts once: mean treated minus mean never-treated in that cell (or in `outer`, e.g. its state).
    Standard errors across cells. minc = fewest treated cells per cohort. Cells hit in several cohorts keep one cluster id."""
    W=W.sort_index(axis=1); g=g.reindex(W.index).fillna(0).astype(int); ev=list(PRE)+list(POST); cell=cell.reindex(W.index); out=cell if outer is None else outer.reindex(W.index)
    b=[];IF=[];nn=[];keep=[]; lev=pd.Index(sorted(cell[g>0].astype(str).unique()))
    for c in G:
        if any(c+e not in W.columns for e in ev+[base]): continue
        X=pd.DataFrame((W[[c+e for e in ev]].values-W[[c+base]].values).astype(float),index=W.index); X=X[X.notna().all(axis=1)]; gi=g.loc[X.index]
        T=X[gi==c].groupby(cell.loc[X.index][gi==c].astype(str)).mean(); ctl=(gi==0)|((gi>c+max(POST)) if nyt else False)
        C0=X[ctl].groupby(out.loc[X.index][ctl].astype(str)); n=C0.size(); C0=C0.mean()[n>=3]; o=pd.Series(T.index,T.index) if outer is None else outer.groupby(cell.astype(str)).first().reindex(T.index).astype(str)
        ok=o.isin(C0.index); T=T[ok]; D=T.values-C0.loc[o[ok]].values
        if len(D)<minc: continue
        d=D.mean(0); u=np.zeros((len(lev),len(ev))); u[lev.get_indexer(T.index)]=(D-d)/np.sqrt(len(D)*(len(D)-1)); b.append(d); IF.append(u); nn.append(len(D)); keep.append(c)
    if len(keep)<2: return None
    U=np.stack(IF,1)
    if top is not None: # sum influence over a wider cluster (cell -> top)
        t=pd.factorize(pd.Series(lev).map(top))[0]; V=np.zeros((t.max()+1,)+U.shape[1:]); np.add.at(V,t,U); U=V*np.sqrt(len(V)/(len(V)-1))
    return dict(G=keep,b=np.array(b),U=U,nn=np.array(nn),p=len(PRE),ev=ev,nc=len(U))
def hybrid(r,c,Ms=(0.,),B=20000,drop=(),exact=False):
    """selection-adjusted (hybrid) interval for the LATT, as in the paper. Simultaneous part over all cohort sets: for each draw the
    best set is searched among prefixes of the cohorts ordered by effect / (size x variance), exact when effects are uncorrelated."""
    import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../code/fullsim')); import lib
    k=[j for j,g in enumerate(r['G']) if g not in drop]; b,U,nn,p=r['b'][k],r['U'][:,k],r['nn'][k].astype(float),r['p']; G=[r['G'][j] for j in k]; n,K=b.shape
    th=b[:,p:].mean(1); Ut=U[:,:,p:].mean(2); Vt=Ut.T@Ut; mp=abs(b[:,:p]).max(1); s=mp<=c; w=nn/nn.sum(); A=w@th; sA=np.sqrt(w@Vt@w)
    if not s.any(): return None
    v=np.where(s,nn,0)/nn[s].sum(); x=v@th; se=np.sqrt(v@Vt@v); d=w-v; kk=np.einsum('sge,s->ge',U[:,:,:p],Ut@v)/se**2
    e2,Q=np.linalg.eigh(Vt); Z=np.random.default_rng(1).standard_normal((B,n))@(Q*np.sqrt(np.maximum(e2,0))).T
    if exact: E=lib.setmat(n)*nn; m=(abs(Z@(E/np.sqrt(np.einsum('si,ij,sj->s',E,Vt,E))[:,None]).T)).max(1)
    else:
        m=np.zeros(B)
        for sg in (1,-1):
            o=np.argsort(-sg*Z/(nn*np.diag(Vt)),1); num=np.cumsum(np.take_along_axis(sg*Z*nn,o,1),1); C=Vt*np.outer(nn,nn); var=np.zeros(B)
            inS=np.zeros((B,n))
            for q in range(n):
                j=o[:,q]; var+=C[j,j]+2*(C[j]*inS).sum(1); inS[np.arange(B),j]=1; m=np.maximum(m,num[:,q]/np.sqrt(var))
    q=np.quantile(m,1-lib.BE); a,bb=lib.truncation(b[None,:,:p],kk[None],np.array([x]),s[None],c); l,h=lib.invert(np.array([x]),np.array([se]),a,bb,lib.AL2,q)
    return dict(keep=[g for g,t in zip(G,s) if t],n=int(nn[s].sum()),ATT=A,sA=sA,LATT=x,se=se,gap=A-x,sgap=np.sqrt(d@Vt@d),lo=l[0],hi=h[0],ci={M:(l[0]-M,h[0]+M) for M in Ms},mstar=max(l[0],-h[0],0),q=q)
def placebo(W,g,cell,outer,G,PRE,POST,base=-1,minc=10,top=None,draws=300,seed=5,cgrid=(1,2,3)):
    """Design-matched placebo. Every treated cell is replaced by a random never-treated cell of the same outer group (state) that gets its
    cohort. Returns placebo p values for the flat and cohorts-differ statistics and the size of the nominal 5% tests."""
    W=W.sort_index(axis=1); g=g.reindex(W.index).fillna(0).astype(int); cell=cell.reindex(W.index).astype(str); out=outer.reindex(W.index).astype(str); ev=list(PRE)+list(POST); p=len(PRE); TR=[];NV=[];keep=[]
    o_of=out.groupby(cell).first()
    for c in G:
        if any(c+e not in W.columns for e in ev+[base]): continue
        X=pd.DataFrame((W[[c+e for e in ev]].values-W[[c+base]].values).astype(float),index=W.index); X=X[X.notna().all(axis=1)]; gi=g.loc[X.index]; n0=gi==0
        C0=X[n0].groupby(out.loc[X.index][n0]); k=C0.size(); C0=C0.mean()[k>=3]; res=[]
        for m in (gi==c,n0):
            T=X[m].groupby(cell.loc[X.index][m]).mean(); o=o_of.reindex(T.index); T=T[o.isin(C0.index)]; res.append(T-C0.loc[o[T.index]].values)
        if len(res[0])<minc: continue
        TR.append(res[0]);NV.append(res[1]);keep.append(c)
    tl=top or (lambda x:x)
    def stats(D,xi):
        lev=pd.Index(sorted(set().union(*[set(map(tl,d.index)) for d in D]))); b=np.array([d.values.mean(0) for d in D]); nn=np.array([len(d) for d in D]); U=np.zeros((len(lev),len(D),len(ev)))
        for j,d in enumerate(D): np.add.at(U[:,j],lev.get_indexer([tl(i) for i in d.index]),(d.values-b[j])/len(d))
        U*=np.sqrt(len(lev)/(len(lev)-1)); w=nn/nn.sum(); P=np.einsum('bs,sge->bge',xi[:,:len(lev)],U[:,:,:p]); pw=w@b[:,:p]; Pw=np.einsum('g,bge->be',w,P)
        def sup(e,q): q=q.reshape(len(q),-1); s=q.std(0); s[s==0]=np.inf; m=(abs(np.ravel(e))/s).max(); return m,np.mean((abs(q)/s).max(1)>=m)
        a,pa=sup(pw,Pw); h,ph=sup(b[:,:p]-pw,P-Pw[:,None]); mp=abs(b[:,:p]).max(1); raw=float(np.sqrt((w[:,None]*(b[:,:p]-pw)**2).sum()/p))
        s=[float(np.mean(mp<=c)) for c in cgrid]; th=b[:,p:].mean(1); A=w@th; uA=np.einsum('g,sge->s',w,U[:,:,p:])/(len(ev)-p)
        return dict(flat=a,pflat=pa,differ=h,pdiffer=ph,spread=raw,kept=s,att=A,t=A/np.sqrt((uA**2).sum()))
    rng=np.random.default_rng(seed); xi=rng.choice([-1.,1.],(1000,6000)); act=stats(TR,xi); R=[]
    pools=[{o:d.index[o_of.reindex(d.index).values==o].values for o in o_of.reindex(d.index).unique()} for d in NV]
    for _ in range(draws):
        D=[]
        for T,N,po in zip(TR,NV,pools):
            idx=[]
            for o,k in o_of.reindex(T.index).value_counts().items():
                q=po.get(o,[]); 
                if len(q): idx+=list(rng.choice(q,k,replace=k>len(q)))
            D.append(N.iloc[N.index.get_indexer(idx)] if len(idx)>1 else T)
        R.append(stats(D,xi))
    R=pd.DataFrame(R); pv={k:float((R[k]>=act[k]).mean()) for k in ('flat','differ','spread')}; pv['att']=float((abs(R.t)>=abs(act['t'])).mean())
    return dict(actual=act,placebo_p=pv,size=dict(flat=float((R.pflat<.05).mean()),differ=float((R.pdiffer<.05).mean()),att=float((abs(R.t)>1.96).mean())),spread_med=float(R.spread.median()),kept_med=np.median(np.array(R.kept.tolist()),0).tolist(),cohorts=len(keep))
