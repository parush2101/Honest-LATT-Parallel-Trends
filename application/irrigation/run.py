"""Run from application/:  python3 irrigation/run.py PATH/analysis_1910.dta   (rules in PROTOCOL.md)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from panel_engine import *
d=pd.read_stata(sys.argv[1],convert_categoricals=False,columns=['inecode','year','population','l_population','yexp2','province_code']); d=d.dropna(subset=['yexp2']); d['year']=d.year.astype(int)
assert not d.duplicated(['inecode','year']).any(); d['y']=100*d.l_population.astype(float).replace([np.inf,-np.inf],np.nan)
W={'pop':d.pivot(index='inecode',columns='year',values='y')}; info=d.groupby('inecode').agg(g=('yexp2','first'),la=('province_code','first')).loc[W['pop'].index]; info['g']=info.g.astype(int)
print('municipalities',len(info),'complete',int(W['pop'].notna().all(axis=1).sum()),'| never',int((info.g==0).sum()),'in',info[info.g==0].la.nunique(),'provinces')
a=lambda **k:analyse(W,info,'pop',base=-10,M=5.,**k); P=(-40,-30,-20); Q=(0,10,20); G=range(1950,1991,10)
a(G=G,PRE=P,POST=Q,cs=(5.,2.5,7.5,10.),lab='main',full=True); a(G=G,PRE=P,POST=Q,cs=(5.,),lab='municipalities as independent units',unit='gp')
a(G=G,PRE=P,POST=Q,same=True,cs=(5.,2.5,7.5,10.),lab='within province',full=True)
a(G=range(1950,2001,10),PRE=P,POST=(0,10),cs=(5.,),lab='post 0-10, cohorts to 2000'); a(G=range(1950,1991,10),PRE=(-30,-20),POST=Q,cs=(5.,),lab='two pre censuses'); a(G=range(1960,1991,10),PRE=P,POST=Q,cs=(5.,),lab='without 1950')
