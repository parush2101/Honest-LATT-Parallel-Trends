from geo import *
c=pd.read_csv(R6+'edu/charter.csv',dtype={'ncessch':str}); print(c.shape,c.groupby('year').size().to_dict()); c=c[(c.enrollment>0)&(c.latitude.notna())]; f=c.groupby('ncessch').agg(y=('year','min'),la=('latitude','last'),lo=('longitude','last')); f=f[(f.la.abs()>5)]
for R in (1.5,3):
    g=expose(f.la,f.lo,f.y,R,2*R); house(g,f'First charter school {R}km',range(2003,2018)); house(g,f'First charter school {R}km',range(2003,2018),st='s')
