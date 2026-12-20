from geo import *
import glob,json,zipfile; from dbf import dbf
yr=lambda s:pd.to_datetime(s,format='mixed',errors='coerce').dt.year
f=dbf(glob.glob(R6+'fire/x/**/*.dbf',recursive=True)[0]); f['y']=pd.to_numeric(f.ig_date.str[:4]); f=f[(f.burnbndac.astype(float)>=5000)&(f.incid_type=='Wildfire')]
E=[('Wildfire',f.burnbndlat,f.burnbndlon,f.y,(5,10,15),range(1995,2020))]
n=pd.read_csv(R6+'npl/npl.csv').dropna(subset=['Latitude','Longitude'])
for col,nm in (('Deletion_Date','Superfund deletion'),('Construction_Completion_Date','Superfund cleanup complete'),('Listing_Date','Superfund listing')):
    e=n.assign(y=yr(n[col])).dropna(subset=['y']); E.append((nm,e.Latitude,e.Longitude,e.y,(3,5),range(1990,2020)))
w=pd.read_csv(R6+'wm/wm.csv',dtype=str); z=zipfile.ZipFile(R6+'hpi/zcta.zip'); zc=pd.read_csv(z.open(z.namelist()[0]),sep='\t',dtype={'GEOID':str}); zc.columns=zc.columns.str.strip(); w=w.merge(zc,left_on='ZIPCODE',right_on='GEOID'); w['o']=yr(w.OPENDATE.str.strip()); w['s']=yr(w.date_super.str.strip()); q=w.dropna(subset=['s'])
E+=[('Walmart first store',w.INTPTLAT,w.INTPTLONG,w.o,(3,5),range(1990,2007)),('Walmart Supercenter',q.INTPTLAT,q.INTPTLONG,q.s,(3,5),range(1992,2007))]
p=pd.DataFrame(json.load(open(R6+'hpi/uspvdb.json'))); p=p[(p.p_year>0)&p.ylat.notna()]; E.append(('Solar farm',p.ylat,p.xlong,p.p_year,(2,5),range(2008,2021)))
t=pd.DataFrame(json.load(open(R6+'hpi/wt.json'))); t=t[(t.p_year>0)&t.ylat.notna()&(pd.to_numeric(t.p_cap,errors='coerce')>=5)]; E.append(('Wind farm',t.ylat,t.xlong,t.p_year,(5,10,15),range(1999,2021)))
c=pd.read_csv(R6+'edu/charter.csv',dtype={'ncessch':str}); c=c[(c.enrollment>0)&(c.latitude.abs()>5)]; c=c.groupby('ncessch').agg(y=('year','min'),la=('latitude','last'),lo=('longitude','last')); E.append(('First charter school',c.la,c.lo,c.y,(1.5,3),range(2003,2018)))
for nm,la,lo,y,RR,G in E:
    for R in RR:
        g=expose(la,lo,y,R,2*R); cellhouse(g,f'{nm} {R}km',G); cellhouse(g,f'{nm} {R}km',G,outer='s')
