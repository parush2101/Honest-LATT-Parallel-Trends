from sch import *
import json
f=pd.read_pickle(R6+'edu/fin.pkl'); f['leaid']=f.leaid.str.zfill(7); f=f[f.year>=1994].drop_duplicates(['leaid','year'])
en=f.enrollment_fall_responsible.where(f.enrollment_fall_responsible>=100)
Y={}
for v,nm in (('rev_local_total','local revenue'),('rev_total','total revenue'),('outlay_capital_total','capital outlay')): f['z']=100*np.log((f[v].where(f[v]>0)/en).astype(float)); Y[nm+' per pupil']=f.pivot(index='leaid',columns='year',values='z')
E1=pd.read_pickle(R6+'edu/enr_e.pkl') if False else None
s=geo.reset_index(); s['leaid']=s.ncessch.str[:7]; s=s[s.ncessch.map(chm)!=1]; cty=d[d.county_code>0].groupby('leaid').county_code.agg(lambda x:x.mode()[0]).astype(int).astype(str).str.zfill(5); st=pd.Series(cty.index.str[:2],cty.index)
def dist(la,lo,yr,R,R2):
    g=near(la,lo,yr,s.ncessch.tolist(),R,R2); l=g.index.str[:7]; pos=g[g>0]; a=pos.groupby(pos.index.str[:7]).min(); neg=(g==-1).groupby(l).any(); o=pd.Series(0,pd.Index(l.unique())); o[neg[neg].index]=-1; o[a.index]=a; return o
t=pd.DataFrame(json.load(open(R6+'hpi/wt.json'))); t=t[(t.p_year>0)&t.ylat.notna()]; t['mw']=pd.to_numeric(t.p_cap,errors='coerce')
p=pd.DataFrame(json.load(open(R6+'hpi/uspvdb.json'))); p=p[(p.p_year>0)&p.ylat.notna()]
EV=[('Wind farm >=50MW 10km',dist(*[t[t.mw>=50][c] for c in ('ylat','xlong','p_year')],10,20),range(2000,2017)),('Wind farm >=50MW 15km',dist(*[t[t.mw>=50][c] for c in ('ylat','xlong','p_year')],15,30),range(2000,2017)),('Solar >=20MW 10km',dist(*[p[p.p_cap_ac>=20][c] for c in ('ylat','xlong','p_year')],10,20),range(2010,2018))]
sh=pd.read_csv('/Users/parusharora/Desktop/Claude_Test/honest-latt-sim/application/shale/shale_panel.csv',dtype={'fips':str}); on=sh.groupby('fips').onset.first(); gs=cty.map(on).fillna(-1).astype(int); EV.append(('Shale boom',gs,range(2001,2013)))
for nm,g,G in EV:
    for k,W in Y.items():
        i=W.index.intersection(g.index[g!=-1]).intersection(cty.index); W1=W.loc[i]
        if nm=='Shale boom': W1=W1.loc[:,1998:]
        screen(es_cell(W1,g,cty,G,(-5,-4,-3,-2) if nm!='Shale boom' else (-4,-3,-2),(0,1,2,3,4),outer=st,minc=8,top=lambda x:x[:2]),(3,5,7,10),f'{nm}: {k}, state controls')
