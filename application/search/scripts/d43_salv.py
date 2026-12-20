from common import *
from d19_leads import show
from pr import pr
from quick import placebo
E=R6+'../round5/d/m_dgccvs9h87/x/Data for Community health teams and health utiliza/Created/'; d=pd.read_stata(E+'MESO_EGRESOS_CDs_NCDs_2005_2018.dta',convert_categoricals=False); t=pd.read_stata(E+'Treatment_mun.dta',convert_categoricals=False).set_index('fake_id'); g=t.fecha10_q2_year.fillna(0).astype(int); g[t.treat!=1]=0; print(g.value_counts().to_dict()); g.index=g.index.astype(int).astype(str); d['u']=d.fake_id.astype(int).astype(str); d['y']=d.fecha_y.astype(int)
for v in ('egres','acsc','egresCDs','egresNCDs'):
    W=d.assign(z=100*np.log(d[v].where(d[v]>0)/d.pop_total_forecast)).pivot(index='u',columns='y',values='z'); i=W.index.intersection(g.index); c=pd.Series(i,i); o=pd.Series('a',i); G=range(2009,2017)
    r=es_cell(W.loc[i],g[i],c,G,(-4,-3,-2),(0,1,2,3),outer=o,minc=5); 
    if r: show(r,f'El Salvador health teams: {v}',(3,5,10)); pr('   placebo',placebo(W.loc[i],g[i],c,o,G,(-4,-3,-2),(0,1,2,3),minc=5,draws=200,cgrid=(3,5,10)))
