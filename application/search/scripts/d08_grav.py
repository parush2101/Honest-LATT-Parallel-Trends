from common import *
import zipfile,os
if not os.path.exists(R6+'grav/p.pkl'):
    z=zipfile.ZipFile(R6+'grav/g.zip'); n=[x for x in z.namelist() if x.startswith('Gravity')][0]; U=['year','iso3_o','iso3_d','country_exists_o','country_exists_d','fta_wto','fta_wto_raw','rta_type','tradeflow_imf_o','tradeflow_baci','wto_o','wto_d','gatt_o','gatt_d']
    hd=pd.read_csv(z.open(n),nrows=2).columns; U=[u for u in U if u in hd]; print(list(hd)); P=[c[(c.year>=1975)&(c.country_exists_o==1)&(c.country_exists_d==1)&(c.iso3_o!=c.iso3_d)][[u for u in U if 'exists' not in u]] for c in pd.read_csv(z.open(n),usecols=U,chunksize=400000)]; pd.concat(P).to_pickle(R6+'grav/p.pkl')
d=pd.read_pickle(R6+'grav/p.pkl'); a=np.where(d.iso3_o<d.iso3_d,d.iso3_o,d.iso3_d); b=np.where(d.iso3_o<d.iso3_d,d.iso3_d,d.iso3_o); d['p']=pd.Series(a,d.index)+'-'+pd.Series(b,d.index); fv='fta_wto'
t=d.groupby(['p','year']).agg(v=('tradeflow_imf_o',lambda x:x.sum(min_count=2)),f=(fv,'max'),w=('gatt_o','min'),w2=('gatt_d','min')).reset_index(); t['y']=100*np.log(t.v.where(t.v>0)); F=t.pivot(index='p',columns='year',values='f').fillna(0); on=F.eq(1); g=pd.Series(0,F.index); ev=on.any(axis=1); f=on.idxmax(axis=1); rev=pd.Series([(F.loc[q,f[q]:]==0).any() if ev[q] else False for q in F.index],F.index); g[ev]=f[ev]; g[rev]=-1
Y=t.pivot(index='p',columns='year',values='y'); ci=pd.Series(Y.index.str[:3],Y.index); cj=pd.Series(Y.index.str[4:],Y.index)
import scipy.sparse as sp; from scipy.sparse.linalg import lsqr
C=pd.Index(sorted(set(ci)|set(cj))); D=(sp.csr_matrix((np.ones(len(Y)),(np.arange(len(Y)),C.get_indexer(ci))),(len(Y),len(C)))+sp.csr_matrix((np.ones(len(Y)),(np.arange(len(Y)),C.get_indexer(cj))),(len(Y),len(C)))).tocsr()
Z=Y.copy()
for y in Y:
    k=(Y[y].notna()&(g==0)).values
    if k.sum()<500: Z=Z.drop(columns=y); continue
    b=lsqr(D[k],Y[y].values[k],damp=1e-3)[0]; Z[y]=Y[y]-D@b
print(g[g>0].value_counts().sort_index().to_dict())
for lab,W in (('raw',Y),('net of country-year effects',Z)):
    for mn in (20,): screen(es(W[g!=-1],g,[ci,cj],range(1982,2014),(-5,-4,-3,-2),(0,1,2,3,4,5),minn=mn),(5,8,10,15),f'Trade agreement, log trade, {lab}')
