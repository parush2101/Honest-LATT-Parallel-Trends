"""Numbers and figure for the paper's application section: within-play fracking (Bartik et al. design)."""
from bk_ctrl import *
import json,openpyxl
from scipy.stats import chi2
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=R6+'../../honest-latt-sim/application/bartik_shale/'
rows=[(r[2],int(r[3]),float(r[5])) for i,r in enumerate(openpyxl.load_workbook(R6+'../../honest-latt-sim/application/housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)) if i>6 and isinstance(r[2],str) and len(r[2])==5 and r[5] not in ('.',None)]
h=pd.DataFrame(rows,columns=['f','y','v']); O['county HPI']=log100(h.pivot_table(index='f',columns='y',values='v'))
rr=pd.read_stata(p,iterator=True); nm=[x for k,x in rr.value_labels().items() if 'play' in k.lower()][0]
res={}
for k in ('population','county HPI'):
    i=g.index[g!=-1].intersection(O[k].index); r=full(k)[1]
    b,U,nn,pp=r['b'],r['U'],r['nn'].astype(float),r['p']; w=nn/nn.sum(); pool=w@b; Up=np.einsum('g,sge->se',w,U); V=Up.T@Up
    wald=pool[:pp]@np.linalg.solve(V[:pp,:pp],pool[:pp]); pf=1-chi2.cdf(wald,pp)
    th=b[:,pp:].mean(1); se_c=np.sqrt(np.einsum('se->e',0*U[:,:,0:1]).sum()+0) if False else np.sqrt((U[:,:,pp:].mean(2)**2).sum(0))
    names={y:', '.join(sorted({str(nm.get(int(play[f]),play[f])) for f in i if g[f]==y})) for y in r['G']}
    co=[dict(g=int(y),n=int(n),plays=names[y],maxpre=float(abs(b[j,:pp]).max()),effect=float(th[j]),se=float(se_c[j]),pre=b[j,:pp].round(2).tolist(),pre_se=np.sqrt((U[:,j,:pp]**2).sum(0)).round(2).tolist()) for j,(y,n) in enumerate(zip(r['G'],nn))]
    H={}
    for c in (1,1.5,2,3,4,5,7):
        x=hybrid(r,c,Ms=(0.,c))
        if x is None: continue
        naive=(x['LATT']-1.96*x['se']-c,x['LATT']+1.96*x['se']+c)
        Mz=max(0,x['lo']) if x['LATT']>0 else max(0,-x['hi']); Ma=max(0,x['ATT']-x['hi']) if x['ATT']>x['LATT'] else max(0,x['lo']-x['ATT'])
        H[c]=dict(keep=x['keep'],n=x['n'],LATT=x['LATT'],se=x['se'],gap=x['gap'],sgap=x['sgap'],adj=(x['lo'],x['hi']),adjM=x['ci'][c],naiveM=naive,Mstar_zero=Mz,Mstar_att=Ma)
    res[k]=dict(ATT=float(w@th),sATT=float(np.sqrt(V[pp:,pp:].mean())),pool=pool.round(3).tolist(),pre_p=float(pf),n=int(nn.sum()),cohorts=co,H=H,clusters=int(U.shape[0]),controls=int((g[i]==0).sum()))
    if k=='population':
        np.savetxt(OUT+'betahat.csv',pool); np.savetxt(OUT+'sigma.csv',V,delimiter=','); json.dump(dict(numPre=pp,numPost=len(POST),l_vec=[1/len(POST)]*len(POST)),open(OUT+'meta.json','w'))
        # figure
        fig,ax=plt.subplots(1,3,figsize=(13,3.8)); c0=3; kp=set(H[c0]['keep']); ev=list(PRE)+[-1]+list(POST)
        mp=[x['maxpre'] for x in co]; ax[0].bar(range(len(co)),mp,color=['#3b6ea5' if x['g'] in kp else '#c8c8c8' for x in co]); ax[0].axhline(c0,ls='--',c='k',lw=1)
        ax[0].set_xticks(range(len(co))); ax[0].set_xticklabels([str(x['g']) for x in co],rotation=45); ax[0].set_ylabel('largest |pre-treatment coefficient|'); ax[0].set_title('(a) Cohort pre-trends')
        sel=np.array([x['g'] in kp for x in co]); v=np.where(sel,nn,0)/nn[sel].sum(); Uv=np.einsum('g,sge->se',v,U); sv=np.sqrt((Uv**2).sum(0)); su=np.sqrt((Up**2).sum(0))
        for path,s,lab,col in ((pool,su,'all cohorts','#c0504d'),(v@b,sv,'kept cohorts','#3b6ea5')):
            y=np.insert(path,pp,0); e=np.insert(s,pp,0); ax[1].errorbar(np.array(ev)+(0.1 if col=='#3b6ea5' else -0.1),y,yerr=1.96*e,fmt='o-',c=col,ms=4,capsize=2,label=lab)
        ax[1].axhline(0,c='k',lw=.7); ax[1].axvline(-.5,c='k',ls=':',lw=.7); ax[1].legend(frameon=False); ax[1].set_xlabel('years since first fracking in play'); ax[1].set_title('(b) Event study, 100 x log population')
        cs=sorted(H); ax[2].plot(cs,[H[c]['LATT'] for c in cs],'o-',c='#3b6ea5',label='LATT'); ax[2].fill_between(cs,[H[c]['adj'][0] for c in cs],[H[c]['adj'][1] for c in cs],color='#3b6ea5',alpha=.2,label='selection-adjusted, M = 0')
        ax[2].axhline(res[k]['ATT'],c='#c0504d',ls='--',label='ATT'); ax[2].axhline(0,c='k',lw=.7); ax[2].set_xlabel('threshold c'); ax[2].legend(frameon=False,fontsize=8); ax[2].set_title('(c) LATT as the threshold rises')
        plt.tight_layout(); plt.savefig(R6+'../../honest-latt-sim/fracking_play_diagnostic.png',dpi=200)
json.dump(res,open(OUT+'paper_numbers.json','w'),indent=1,default=float)
for k,v in res.items():
    print('##',k,'ATT',round(v['ATT'],2),round(v['sATT'],2),'pre p',round(v['pre_p'],3),'n',v['n'],'controls',v['controls'],'clusters',v['clusters'],'pool',v['pool'])
    for x in v['cohorts']: print('  ',x['g'],x['n'],x['plays'],'pre',x['pre'],'se',x['pre_se'],'effect %.2f (%.2f)'%(x['effect'],x['se']))
    for c,x in v['H'].items(): print('   c',c,x['keep'],x['n'],'LATT %.2f (%.2f) gap %.2f (%.2f)'%(x['LATT'],x['se'],x['gap'],x['sgap']),'adj',np.round(x['adj'],2),'M=c',np.round(x['adjM'],2),'usual M=0',np.round([x['LATT']-1.96*x['se'],x['LATT']+1.96*x['se']],2),'naive M=c',np.round(x['naiveM'],2),'M* zero %.2f M* ATT %.2f'%(x['Mstar_zero'],x['Mstar_att']))
