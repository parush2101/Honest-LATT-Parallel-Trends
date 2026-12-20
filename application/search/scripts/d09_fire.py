from geo import *
import glob; from dbf import dbf
f=dbf(glob.glob(R6+'fire/x/**/*.dbf',recursive=True)[0]); print(f.columns.tolist()); print(f.head(2).T.to_string())
yc=[c for c in f if 'ig_date' in c.lower() or c.lower()=='ig_date'][0]; la=[c for c in f if 'LAT' in c.upper()][0]; lo=[c for c in f if 'LON' in c.upper()][0]; ac=[c for c in f if 'ACRE' in c.upper() or 'BNDAC' in c.upper()][0]; ty=[c for c in f if 'TYPE' in c.upper()]
f['y']=pd.to_numeric(f[yc].str.extract(r'(\d{4})')[0]); f=f[f[ac].astype(float)>=5000]; 
for t in ty: 
    if f[t].str.contains('Wildfire').any(): f=f[f[t]=='Wildfire']
print(len(f),f.y.min(),f.y.max())
for R in (5,10,15): g=expose(f[la],f[lo],f.y,R,2*R); house(g,f'Wildfire {R}km',range(1995,2020),minn=15); house(g,f'Wildfire {R}km',range(1995,2020),minn=15,st='s')
