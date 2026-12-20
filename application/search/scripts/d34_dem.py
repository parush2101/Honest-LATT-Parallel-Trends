from common import *
from pr import pr
from quick import placebo
import json
def wd(i): 
    q=pd.DataFrame([(r['countryiso3code'],int(r['date']),r['value']) for r in json.load(open(R6+f'wdi/{i}.json'))[1]],columns=['c','y','v']); q=q[q.c!='']; return q.pivot_table(index='c',columns='y',values='v',aggfunc='first').astype(float)
O={'GDP per head':log100(wd('NY.GDP.PCAP.KD')),'infant mortality':log100(wd('SP.DYN.IMRT.IN'))}
r=pd.read_csv(R6+'wdi/political-regime.csv'); r=r[r.Code.notna()&(r.Year>=1955)]; r['z']=r['Political regime'].isin(['Electoral democracy','Liberal democracy']).astype(float); print(r['Political regime'].unique()); D=r.pivot_table(index='Code',columns='Year',values='z')
for nm,S in (('Democratisation',D),('Autocratisation',1-D)):
    g=pd.Series(-1,S.index)
    for u in S.index:
        v=S.loc[u].dropna()
        if len(v)<30: continue
        if v.max()==0: g[u]=0
        elif v.iloc[0]==0: g[u]=v.idxmax()
    print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum())
    for dec in (5,):
        for k,W in O.items():
            i=W.index.intersection(g.index[g!=-1]); gi=g[i]; screen(es(W.loc[i],gi,pd.Series(i,i),range(1965,2018),(-5,-4,-3,-2),(0,1,2,3,4),minn=4),(2,3,5),f'{nm}: {k}')
