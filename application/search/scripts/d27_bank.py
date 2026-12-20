from bk import *
for nm,g in (('National->state',N2S),('State->national',S2N),('Nonmember->Fed member',NM2SM),('Thrift->commercial',T2C)):
    print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum())
    for k in O:
        for l,s in (('state',st),('size',sz),('none',None)):
            r=es(O[k][(g!=-1).values],g,pd.Series(g.index,g.index),range(1996,2020),(-5,-4,-3,-2),(0,1,2,3,4),strata=s,minn=15)
            if r: show(r,f'{nm}, log {k}, {l}',(3,5,7))
