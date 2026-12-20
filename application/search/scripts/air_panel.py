from common import *
import glob
a=pd.concat([pd.read_csv(f,on_bad_lines='skip') for f in sorted(glob.glob(R6+'air/[12]*.csv'))]); a=a[a.year>=1996]; print(a.shape,a.groupby('year').size().to_dict())
for v in ('nsmiles','passengers','fare','large_ms','fare_lg','lf_ms','fare_low'): a[v]=pd.to_numeric(a[v].astype(str).str.replace(',',''),errors='coerce')
a['r']=a.airport_1+'-'+a.airport_2; print('dups',a.duplicated(['year','quarter','r']).sum()); a=a.drop_duplicates(['year','quarter','r'])
a['rev']=a.fare*a.passengers; LCC={'WN','B6','FL','F9','NK','G4','TZ','HP','SY','VX','NJ','KP','W7','J7','N7','ZW','DH','MX'}
for k,S in (('wn',{'WN'}),('lcc',{'WN','B6','FL','F9','NK','G4','TZ','SY','VX','NJ','KP','W7','J7','N7','DH'}),('b6',{'B6'}),('fl',{'FL'}),('nk',{'NK'}),('f9',{'F9'}),('g4',{'G4'})): a[k]=(a.carrier_lg.isin(S)|a.carrier_low.isin(S)).astype(int)
p=a.groupby(['r','year']).agg(c1=('citymarketid_1','first'),c2=('citymarketid_2','first'),mi=('nsmiles','first'),q=('quarter','nunique'),pax=('passengers','mean'),rev=('rev','mean'),flow=('fare_low','mean'),ms=('large_ms','mean'),**{k:(k,'sum') for k in ('wn','lcc','b6','fl','nk','f9','g4')}).reset_index(); p['fare']=p.rev/p.pax; p.to_pickle(R6+'air/panel.pkl'); print(p.describe().T.to_string())
