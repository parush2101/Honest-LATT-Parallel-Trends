from hc import *
for kd in ('any','net','last'):
    g=closures(kd); print('##',kd,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum(),flush=True); run(g,'income per head',f'Hospital closure {kd}')
g=closures('any'); sm=pp[2000]
run(g,'income per head','any, pop<50k',sm<50000); run(g,'income per head','any, pop>=50k',sm>=50000); run(g,'income per head','any, pop>=50k later-treated',sm>=0,nyt=True,G=range(1991,2012),pl=0)
