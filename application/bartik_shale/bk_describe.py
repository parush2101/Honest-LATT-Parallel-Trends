"""Treated counties in the kept (c=3) and dropped cohorts before the boom (2000, before every cohort is treated)."""
from bk_ctrl import *
v=['ind_emp_agMine','ind_empTot','surban_popUrban','seduc_collP','totAll_val1993']
z=pd.read_stata(p,columns=['year','fips']+v,convert_categoricals=False); z['f']=z.fips.astype(int).astype(str).str.zfill(5); z=z[z.year==2000].drop_duplicates('f').set_index('f')
r=full('population')[1]; i=g.index[g.isin(r['G'])]; i=[f for f in i if f in O['population'].index]
D=pd.DataFrame(index=i); D['g']=g[i]; D['pop']=np.exp(O['population'].loc[i,2000]/100)/1000; D['inc']=np.exp(O['income per head'].loc[i,2000]/100)/1000
D['g9500']=O['population'].loc[i,2000]-O['population'].loc[i,1995]; D['agmine']=100*(z.ind_emp_agMine/z.ind_empTot).reindex(i); D['urban']=100*z.surban_popUrban.reindex(i); D['coll']=100*z.seduc_collP.reindex(i); D['oilgas']=z.totAll_val1993.reindex(i)/1e6
K={2003,2007,2008,2009,2012}; D['kept']=D.g.isin(K)
if __name__=='__main__':
    print(D.kept.value_counts().to_dict(),D.isna().sum().to_dict()); c=[x for x in D if x not in('g','kept')]
    print(D.groupby('kept')[c].agg(['mean','median']).T.round(2)); print(D.groupby('g')[c].median().round(2))
    print({x:round(float((D[D.kept][x].mean()-D[~D.kept][x].mean())/np.sqrt(D[D.kept][x].var()/D.kept.sum()+D[~D.kept][x].var()/(~D.kept).sum())),1) for x in c}); print(D.nlargest(6,'pop')[['g','pop']])
    s=D.groupby('kept')['pop'].sum(); print('population share kept',s[True]/s.sum())
