from ws import *
g=timing()
for k in ('capital outlay','enrollment'): run(g,k,'wind>=1MW',pl=200)
for mw in (10,50): run(timing(mw=mw),'local revenue',f'wind>={mw}MW',pl=200)
run(g,'local revenue','no Texas',keep=lambda x:x[:2]!='48',pl=200)
run(g,'local revenue','later-treated controls',nyt=True,G=range(2000,2015))
