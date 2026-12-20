from common import *
import zipfile
h=pd.read_csv(R6+'hpi/tract.csv',dtype={'tract':str},usecols=['tract','year','hpi'],na_values=['.','']); h['tract']=h.tract.str.zfill(11); h['y']=100*np.log(pd.to_numeric(h.hpi,errors='coerce').astype(float)); W=h.pivot(index='tract',columns='year',values='y').astype('float32')
best=None
for f,c in (('gaz.zip','2020'),('gaz10.zip','2010')):
    z=zipfile.ZipFile(R6+'hpi/'+f); g=pd.read_csv(z.open(z.namelist()[0]),sep='\t',dtype={'GEOID':str},encoding='latin1'); g.columns=g.columns.str.strip(); g=g.set_index('GEOID')[['INTPTLAT','INTPTLONG']]; m=W.index.isin(g.index).mean(); print(c,m)
    if best is None or m>best[0]: best=(m,g)
L=best[1].reindex(W.index); W=W[L.INTPTLAT.notna()]; W.to_pickle(R6+'hpi/W.pkl'); L.loc[W.index].to_pickle(R6+'hpi/L.pkl'); print(W.shape,W.notna().sum().to_dict())
