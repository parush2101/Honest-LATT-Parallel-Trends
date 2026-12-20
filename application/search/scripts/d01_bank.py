from common import *
d=pd.read_csv(R5+'fdic/zip.csv',dtype={'zip':str}); d=d[d.y<=2021]; N=d.pivot(index='zip',columns='y',values='n').fillna(0); P=N>0
last=P.apply(lambda r:max([y for y in N if r[y]]),axis=1); first=P.idxmax(axis=1); cont=pd.Series([P.loc[z,f:l].all() for z,f,l in zip(N.index,first,last)],N.index); alw=P.all(axis=1); T=cont&(last<2021)&(last-first>=5)
g=pd.Series(-1,N.index); g[alw]=0; g[T]=last[T]+1; g=g[g>=0]; one=N[1998].between(1,2)
import zipfile
F=[]
for y in range(1998,2022):
    z=zipfile.ZipFile(R6+f'zbp/{y}.zip'); x=pd.read_csv(z.open(z.namelist()[0]),dtype={'zip':str,'ZIP':str},encoding='latin1'); x.columns=x.columns.str.lower(); x['y']=y; x=x[['zip','y','est','emp','ap']]; F.append(x)
z=pd.concat(F); z['zip']=z.zip.str.zfill(5)
for v in ('est','emp','ap'):
    W=log100(z.pivot(index='zip',columns='y',values=v).astype(float)); W=W[W.index.isin(g.index)]; z3=pd.Series(W.index.str[:3],W.index)
    if v!='est': W=W.where(W.gt(0))
    small=W.index[z[z.y==1998].set_index('zip').est.reindex(W.index)>=20]; gg=g.reindex(W.index); ctl=one.reindex(W.index)
    for lab,k in (('all',W.index),('controls with 1-2 branches',W.index[(gg>0)|ctl])):
        for pre in ((-5,-4,-3,-2),):
            screen(es(W.loc[k],g,z3,range(2004,2018),pre,(0,1,2,3,4)),(1,2,3,5),f'ZIP last branch, log {v}, {lab}',full=lab!='all')
    k=W.index[(gg>0)|ctl]; screen(es(W.loc[k],g,z3,range(2004,2018),(-5,-4,-3,-2),(0,1,2,3,4),strata=z3),(1,2,3,5),f'ZIP last branch, log {v}, within zip3',full=False)
