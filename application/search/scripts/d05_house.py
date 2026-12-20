from geo import *
import zipfile,json
yr=lambda s:pd.to_datetime(s,format='mixed',errors='coerce').dt.year
n=pd.read_csv(R6+'npl/npl.csv').dropna(subset=['Latitude','Longitude'])
for col,nm in (('Deletion_Date','Superfund deletion'),('Construction_Completion_Date','Superfund cleanup complete'),('Listing_Date','Superfund listing')):
    e=n.assign(y=yr(n[col])).dropna(subset=['y'])
    for R in (3,5): g=expose(e.Latitude,e.Longitude,e.y,R,2*R); house(g,f'{nm} {R}km',range(1992,2020)); 
w=pd.read_csv(R6+'wm/wm.csv',dtype=str); z=zipfile.ZipFile(R6+'hpi/zcta.zip'); zc=pd.read_csv(z.open(z.namelist()[0]),sep='\t',dtype={'GEOID':str}); zc.columns=zc.columns.str.strip(); w=w.merge(zc,left_on='ZIPCODE',right_on='GEOID'); w['o']=yr(w.OPENDATE.str.strip()); w['s']=yr(w.date_super.str.strip()); print('walmart matched',len(w))
for R in (3,5):
    g=expose(w.INTPTLAT,w.INTPTLONG,w.o,R,2*R); house(g,f'Walmart first store {R}km',range(1990,2007))
    q=w.dropna(subset=['s']); g=expose(q.INTPTLAT,q.INTPTLONG,q.s,R,2*R); house(g,f'Walmart Supercenter {R}km',range(1992,2007))
p=pd.DataFrame(json.load(open(R6+'hpi/uspvdb.json'))); p=p[(p.p_year>0)&p.ylat.notna()]
for R in (2,5): g=expose(p.ylat,p.xlong,p.p_year,R,2*R); house(g,f'Solar farm {R}km',range(2010,2022))
t=pd.DataFrame(json.load(open(R6+'hpi/wt.json'))); t=t[(t.p_year>0)&t.ylat.notna()&(pd.to_numeric(t.p_cap,errors='coerce')>=5)]
for R in (5,10): g=expose(t.ylat,t.xlong,t.p_year,R,2*R); house(g,f'Wind farm {R}km',range(1999,2020))
