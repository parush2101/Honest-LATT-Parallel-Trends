from common import *
import glob
D=pd.read_csv(R6+'edu/directory.csv',usecols=lambda c:c in ('unitid','year','inst_name','state_abbr','inst_control','institution_level','offering_highest_level','offering_highest_degree','date_closed'),encoding='latin1',low_memory=False); D=D.drop_duplicates(['unitid','year'])
e=pd.concat([pd.read_csv(f) for f in sorted(glob.glob(R6+'edu/ef/*.csv'))]); e=e[e.enrollment>=0].drop_duplicates(['unitid','year','level_of_study']); q=e.pivot(index=['unitid','year'],columns='level_of_study',values='enrollment').add_prefix('L'); D=D.merge(q.reset_index(),on=['unitid','year'],how='outer'); D.to_pickle(R6+'edu/coll.pkl')
print(D.groupby('year').agg(n=('inst_name','count'),u=('inst_name',lambda x:x.astype(str).str.contains('UNIV',case=False).sum()),tot=('L99','count'),ug=('L1','count'),hl=('offering_highest_level',lambda x:(x>0).sum()),doc=('offering_highest_level',lambda x:(x==9).sum())).T.to_string())
