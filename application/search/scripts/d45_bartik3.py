from bk2 import *
r=pd.read_stata(p,iterator=True); vl=r.value_labels(); L=[x for k,x in vl.items() if 'play' in k.lower()]; nm=L[0] if L else {}
t=pd.DataFrame({'g':g,'play':play}); t=t[t.g>0]; t['name']=[nm.get(int(x),x) for x in t.play]; print(t.groupby(['g','name']).size())
W=O['population']; 
def coh(y):
    i=g.index[(g==y)]; o=[]
    for f in i:
        c0=g.index[(g==0)&(play==play[f])].intersection(W.index); o.append([(W.loc[f,y+e]-W.loc[f,y-1])-(W.loc[c0,y+e]-W.loc[c0,y-1]).mean() for e in range(-5,5)])
    return np.nanmean(np.array(o,float),0)
tot=0;n=0
for y in sorted(t.g.unique()):
    if (g==y).sum()<4: continue
    v=coh(y); sl=np.polyfit(range(-5,0),v[:5],1)[0]; print(int(y),(g==y).sum(),np.round(v,1),'effect',v[5:].mean().round(2),'trend continued',(sl*3).round(2)); tot+=(g==y).sum()*(v[5:].mean()-3*sl); n+=(g==y).sum()
print('ATT after removing each cohort linear trend',tot/n)
for drop in (2010,2001): run('population',f'without {drop} cohort',G=[y for y in G0 if y!=drop],cs=(1,2,3))
# placebo distribution of the gap
i=g.index.intersection(W.index); rng=np.random.default_rng(3); act=None; P=[]
nev=i[g[i]==0]; GG=[2001,2003,2005,2007,2008,2009,2010,2012]
D={y:{f:(W.loc[f,[y+e for e in range(-5,5)]]-W.loc[f,y-1]).values.astype(float) for f in i} for y in GG}; bar={y:{q:np.nanmean([D[y][f] for f in nev if play[f]==q],0) for q in play.unique() if any(play[f]==q for f in nev)} for y in GG}
def est(sel):
    w=[];b=[]
    for y in GG: X=np.array([D[y][f]-bar[y][play[f]] for f in sel[y]]); w.append(len(X)); b.append(np.nanmean(X,0))
    w=np.array(w);b=np.array(b);mp=abs(b[:,:4]).max(1);th=b[:,5:].mean(1);A=w@th/w.sum();u=mp<=3;return A,(w[u]@th[u]/w[u].sum() if u.any() else np.nan)
a=est({y:[f for f in i if g[f]==y and play[f] in bar[y]] for y in GG}); byp={q:[f for f in nev if play[f]==q] for q in play.unique()}
for _ in range(2000):
    s={y:[byp[play[f]][rng.integers(len(byp[play[f]]))] for f in i if g[f]==y and byp[play[f]]] for y in GG}; P.append(est(s))
P=np.array(P); d=P[:,0]-P[:,1]; print('actual',np.round(a,2),'gap',round(a[0]-a[1],2),'placebo p gap',np.nanmean(abs(d)>=abs(a[0]-a[1])),'LATT',np.nanmean(abs(P[:,1])>=abs(a[1])))
