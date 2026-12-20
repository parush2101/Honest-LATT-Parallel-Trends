from colls import *
print('levels',lev.value_counts().to_dict(),ct.value_counts().to_dict()); 
for nm,g in (('rename',gU),('master',gM),('doctor',gD),('bach',gB)): print(nm,g[g.index.isin(four)&(g>0)].value_counts().sort_index().to_dict(),'never',(g[g.index.isin(four)]==0).sum())
for nm,g,un in (('Renamed university',gU,four),('First graduate program',gM,four),('First doctorate',gD,four),('2-yr adds bachelor',gB,pubs)):
    for o,W in Y.items():
        for pre,post in (((-5,-4,-3,-2),(0,1,2,3,4)),((-4,-3,-2),(0,1,2,3))):
            W1=W[W.index.isin(un)]
            for l,s in (('',None),(' by control',ct)): screen(es(W1,g,st,range(1991,2020),pre,post,strata=s,minn=10),(3,5,7,10),f'{nm} {o} pre{len(pre)}{l}')
