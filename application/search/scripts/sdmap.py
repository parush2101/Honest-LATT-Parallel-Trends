from common import *
import json,shapefile; from shapely.geometry import shape,Point; from shapely.strtree import STRtree
t=pd.DataFrame(json.load(open(R6+'hpi/wt2.json'))); t=t[(t.p_year>0)&t.ylat.notna()]; p=pd.DataFrame(json.load(open(R6+'hpi/uspvdb.json'))); p=p[(p.p_year>0)&p.ylat.notna()]
out=[]
for k in ('unsd','elsd','scsd'):
    r=shapefile.Reader(R6+f'sd/{k}.zip'); G=[shape(s.__geo_interface__) for s in r.shapes()]; ids=[x['GEOID'] for x in r.records()]; tr=STRtree(G)
    for nm,q,x,y in (('wind',t,'xlong','ylat'),('solar',p,'xlong','ylat')):
        pts=[Point(a,b) for a,b in zip(q[x].astype(float),q[y].astype(float))]; i,j=tr.query(pts,predicate='within'); out.append(pd.DataFrame(dict(kind=nm,leaid=[ids[a] for a in j],year=q.p_year.values[i],mw=pd.to_numeric(q.t_cap/1000 if nm=='wind' else q.p_cap_ac,errors='coerce').values[i],proj=(q.p_name if nm=='wind' else q.case_id).astype(str).values[i],layer=k)))
o=pd.concat(out); o.to_pickle(R6+'sd/map.pkl'); print(o.groupby(['kind','layer']).agg(n=('leaid','size'),d=('leaid','nunique')),len(t),len(p))
