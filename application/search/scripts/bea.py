from common import *
import zipfile,io,os
p=R6+'bea/c.pkl'
if not os.path.exists(p):
    x=pd.read_csv(zipfile.ZipFile(R6+'bea/CAINC4.zip').open('CAINC4__ALL_AREAS_1969_2025.csv'),encoding='latin1',low_memory=False); x['f']=x.GeoFIPS.astype(str).str.replace('"','').str.strip().str.zfill(5); x=x[x.LineCode.isin([10,20,30,50,60,70,7010,7020])&~x.f.str.endswith('000')&(x.f<'57000')]; print(x.groupby('LineCode').Description.first()); x.to_pickle(p)
x=pd.read_pickle(p); yrs=[c for c in x.columns if c.isdigit() and 1985<=int(c)<=2023]
def tab(l): q=x[x.LineCode==l].set_index('f')[yrs].apply(pd.to_numeric,errors='coerce'); q.columns=[int(c) for c in yrs]; return q
pop=tab(20); B={'income per head':log100(tab(30)),'wages per head':log100(tab(50)/pop),'population':log100(pop)}
if (x.LineCode==7020).any(): B['wage jobs']=log100(tab(7020))
