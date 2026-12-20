from common import *
p=R5+'m_gnf9khrbb9/x/Replication Files Crime on the Move The Effect of/Data/'; d=pd.read_stata(p+'ucr_uber.dta',convert_categoricals=False); d['id']=d.city_name.str.strip()+'|'+d.state_abb; d['year']=d.year.astype(int)
for v in ('Propertycrime','Violentcrime','Motorvehicletheft'):
    d['y']=100*np.log((pd.to_numeric(d[v],errors='coerce')+1)/pd.to_numeric(d.Population,errors='coerce')); W=d.pivot_table(index='id',columns='year',values='y'); g=d.groupby('id').launch_year.first().astype(int); st=d.groupby('id').state_abb.first()
    screen(es(W,g,st,range(2012,2017),(-5,-4,-3,-2),(0,1),nyt=True,minn=13),(3,5,8,12),f'Ridesharing, log {v} rate, not-yet-treated')
