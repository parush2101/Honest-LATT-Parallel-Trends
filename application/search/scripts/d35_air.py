from common import *
from pr import pr
from quick import placebo
import zipfile,os,glob
p=R6+'coal/mon.pkl'
if not os.path.exists(p):
    L=[]
    for y in range(1990,2024):
        a=pd.read_csv(zipfile.ZipFile(R6+f'coal/aqs/{y}.zip').open(f'annual_conc_by_monitor_{y}.csv'),low_memory=False,usecols=['State Code','County Code','Site Num','Parameter Code','POC','Latitude','Longitude','Sample Duration','Year','Observation Percent','Arithmetic Mean','Event Type'],dtype={'State Code':str})
        a=a[a['Parameter Code'].isin([42401,42602,88101,44201,81102])&(a['Observation Percent']>=50)&(a['Sample Duration'].isin(['1 HOUR','24 HOUR','8-HR RUN AVG BEGIN HOUR','24-HR BLK AVG']))]; a['s']=a['State Code'].str.zfill(2)+a['County Code'].astype(str).str.zfill(3)+a['Site Num'].astype(str).str.zfill(4)
        L.append(a.groupby(['Parameter Code','s','Year']).agg(v=('Arithmetic Mean','mean'),la=('Latitude','first'),lo=('Longitude','first')).reset_index())
    pd.concat(L).to_pickle(p)
m=pd.read_pickle(p); T=lambda a:a[:2]
op=pd.read_pickle(R6+'coal/Operating.pkl'); re_=pd.read_pickle(R6+'coal/Retired.pkl'); N=lambda q,c:pd.to_numeric(q[c],errors='coerce')
for q in (op,re_): q['mw']=N(q,'Nameplate Capacity (MW)'); q['la']=N(q,'Latitude'); q['lo']=N(q,'Longitude'); q['coal']=q.Technology.astype(str).str.contains('Coal')
rc=re_[re_.coal]; rc=rc.assign(y=N(rc,'Retirement Year')); live=set(op[op.coal]['Plant ID']); pl=rc.groupby('Plant ID').agg(y=('y','max'),mw=('mw','sum'),la=('la','first'),lo=('lo','first')); pl=pl[~pl.index.isin(live)&pl.la.notna()]
gas=op[op.Technology.astype(str).str.contains('Natural Gas Fired Combined')].assign(y=lambda q:N(q,'Operating Year')).groupby('Plant ID').agg(y=('y','min'),mw=('mw','sum'),la=('la','first'),lo=('lo','first')); gas=gas[gas.y>=1990]
allc=pd.concat([rc[['la','lo']],op[op.coal][['la','lo']]]).dropna()
def hav(a,b,c,d): a,b,c,d=map(np.radians,(a,b,c,d)); return 12742*np.arcsin(np.sqrt(np.sin((c-a)/2)**2+np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2))
if __name__=='__main__':
  for code,pn in ((42401,'SO2'),(88101,'PM2.5'),(42602,'NO2'),(44201,'ozone'),(81102,'PM10')):
    q=m[m['Parameter Code']==code]; W=q.pivot(index='s',columns='Year',values='v'); W=100*np.log(W.where(W>0)); ll=q.groupby('s')[['la','lo']].first().loc[W.index]
    for en,e in (('coal plant closes',pl[pl.mw>=50]),('gas plant opens',gas[gas.mw>=100])):
      for R in (25,50):
        dd=hav(ll.la.values[:,None],ll.lo.values[:,None],e.la.values[None],e.lo.values[None]); g=pd.Series(np.where(dd<=R,e.y.values[None],9999).min(1),W.index).astype(int); near=(dd<=2*R).any(1); g[(g==9999)]=0; g[(g==0)&near]=-1
        i=g.index[g!=-1]; cell=pd.Series(W.index.str[:5],W.index); one=pd.Series('us',W.index)
        try: r=placebo(W.loc[i],g[i],cell[i],one[i],range(1995,2020),(-4,-3,-2),(0,1,2,3),top=T,draws=150,minc=8,cgrid=(3,5,10)); pr(f'{pn}, {en} {R}km ({r["cohorts"]} coh)',r)
        except Exception as x: print(pn,en,R,repr(x)[:80])
