"""Added after the main run. Is the 1960 cohort's effect what not-yet-irrigated places also show over the same censuses? Cohorts 1990-2010 have no irrigation before g."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from panel_engine import *
d=pd.read_stata(sys.argv[1],convert_categoricals=False,columns=['inecode','year','l_population','yexp2','province_code']).dropna(subset=['yexp2']); d['year']=d.year.astype(int)
Y=(100*d.pivot(index='inecode',columns='year',values='l_population')).dropna(); I=d.groupby('inecode').agg(g=('yexp2','first'),la=('province_code','first')).loc[Y.index]; pv=sorted(I.la.unique())
yr=[1910,1920,1930,1940,1960,1970,1980]; D=Y[yr].sub(Y[1950],axis=0)
def path(a,b,m=None):
    A,B=I.g.isin(a),I.g.isin(b); 
    if m is not None: A,B=A&m,B&m
    e=lambda k:(D[A&k].mean()-D[B&k].mean()).values; x=e(I.la>-1); J=np.array([e(I.la!=p) for p in pv]); return x,np.sqrt((len(pv)-1)/len(pv)*((J-J.mean(0))**2).sum(0)),int(A.sum()),int(B.sum())
def show(n,a,b,m=None,last=7):
    x,s,na,nb=path(a,b,m); print(f"{n:58} n={na},{nb} |",' '.join(f"{y}:{v:+.1f}({z:.1f})" for y,v,z in list(zip(yr,x,s))[:last]))
print('change in 100 x log population since 1950, first group minus second')
show('irrigated by 1960 vs never',[1960],[0]); show('irrigated only by 1990 vs never (placebo to 1980)',[1990],[0]); show('irrigated only by 2000 or 2010 vs never (placebo)',[2000,2010],[0]); show('irrigated by 1960 vs irrigated only by 1990 or later',[1960],[1990,2000,2010])
