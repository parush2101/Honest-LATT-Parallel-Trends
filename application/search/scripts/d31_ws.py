from ws import *
g=timing(); print('treated by year',g[g>0].value_counts().sort_index().to_dict(),'never',(g==0).sum()); print('states',g[g>0].index.str[:2].value_counts().head(10).to_dict())
run(g,'local revenue','MAIN wind>=1MW in district',pl=500)
for k in ('property tax','total revenue','capital outlay','enrollment'): run(g,k,'wind>=1MW',pl=200)
