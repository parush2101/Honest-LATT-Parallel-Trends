"""Robustness table for the application section, and where the truncation limits of the selection adjustment lie."""
from bk2 import *
import json,os,sys; sys.path.insert(0,R6+"../../honest-latt-sim/code/fullsim"); import lib
OUT=R6+'../../honest-latt-sim/application/bartik_shale/'
def fit(k,out=play,gg=g):
    i=gg.index[gg!=-1].intersection(O[k].index); return es_cell(O[k].loc[i],gg[i],cell[i],G0,PRE,POST,outer=out[i],minc=4)
ps=play+'_'+pd.Series(play.index.str[:2],play.index); R={}
main=fit('population')
for lab,r,dr in (('Main',main,()),('Without Niobrara',main,(2010,)),('Without 2007 cohort',main,(2007,)),('Play x state',fit('population',ps),()),('Authors population',fit('authors population'),())):
    for c in (2.,3.,4.):
        x=hybrid(r,c,drop=dr); nn=[int(n) for q,n in zip(r['G'],r['nn']) if q not in dr]
        if c==3: R[lab]={a:x[a] for a in ('ATT','sA','LATT','se','gap','sgap','lo','hi','keep','n')}; R[lab]['treated']=sum(nn)
        print(lab,'c',c,'n',sum(nn),'ATT %.3f (%.3f) LATT %.3f (%.3f) gap %.3f (%.3f) adj [%.2f,%.2f]'%tuple(x[a] for a in ('ATT','sA','LATT','se','gap','sgap','lo','hi')),x['keep'],x['n'])
json.dump(R,open(OUT+'robustness_table.json','w'),indent=1,default=float)
print('leave one out'); 
for y in main['G']: x=hybrid(main,3.,drop=(y,)); print(y,'ATT %.2f LATT %.2f gap %.2f (%.2f)'%(x['ATT'],x['LATT'],x['gap'],x['sgap']))
b,U,nn,p=main['b'],main['U'],main['nn'].astype(float),main['p']; mp=abs(b[:,:p]).max(1); se=np.sqrt((U**2).sum(0))[:,:p]
for q,m,j in zip(main['G'],mp,range(99)): print(q,'max pre %.2f'%m,'se there %.2f'%se[j][abs(b[j,:p]).argmax()])
for c in (1.,1.5,2.,3.,4.,5.,7.):
    x=hybrid(main,c); s=mp<=c; v=np.where(s,nn,0)/nn[s].sum(); Ut=U[:,:,p:].mean(2); kk=np.einsum('sge,s->ge',U[:,:,:p],Ut@v)/x['se']**2
    a,bb=lib.truncation(b[None,:,:p],kk[None],np.array([x['LATT']]),s[None],c); a=np.ravel(a); bb=np.ravel(bb); print('c',c,'LATT %.2f'%x['LATT'],'dist to limits in se: %.1f below, %.1f above'%((x['LATT']-a[0])/x['se'],(bb[0]-x['LATT'])/x['se']),'usual [%.2f,%.2f] adj [%.2f,%.2f]'%(x['LATT']-1.96*x['se'],x['LATT']+1.96*x['se'],x['lo'],x['hi']))
