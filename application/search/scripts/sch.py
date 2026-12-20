from common import *
from scipy.spatial import cKDTree
d=pd.read_pickle(R6+'edu/ccd.pkl'); d=d[d.year<=2023]
def xyz(la,lo): la,lo=np.radians(np.asarray(la,float)),np.radians(np.asarray(lo,float)); return 6371*np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]
geo=d[d.latitude.abs()>5].sort_values('year').groupby('ncessch').agg(la=('latitude','last'),lo=('longitude','last'),loc=('urban_centric_locale','last'))
E=d[d.enrollment>0]; first=E.groupby('ncessch').year.min(); last=E.groupby('ncessch').year.max()
chm=d.groupby('ncessch').charter.max()
def near(la,lo,yr,ids,R,R2):
    g0=geo.loc[ids]; t=cKDTree(xyz(la,lo)); P=xyz(g0.la,g0.lo); yr=np.asarray(yr).astype(int)
    return pd.Series([yr[i].min() if len(i) else (-1 if len(j) else 0) for i,j in zip(t.query_ball_point(P,R),t.query_ball_point(P,R2))],g0.index)
