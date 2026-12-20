exec(open('/Users/parusharora/Desktop/Claude_Test/did_frame/round6/s/d18_stress_w.py').read().split("if __name__")[0]); import sys
from d19_leads import show
for mw,R in ((20,10),(1,10),(50,10)):
    g=dist(*[t[t.mw>=mw][c] for c in ('ylat','xlong','p_year')],R,2*R); cg=g[g>0]
    for k in OUT:
        W=Y[k]; i=W.index.intersection(g.index[g!=-1]).intersection(cty.index); r=es_cell(W.loc[i],g,cty,range(2000,2017),(-5,-4,-3,-2),(0,1,2,3,4),outer=st,minc=8,top=T); show(r,f'Wind >={mw}MW {R}km {k}',(3,5,7))
    W=Y[OUT[0]]; i=W.index.intersection(g.index[g!=-1]).intersection(cty.index); print('treated counties by state',cty.loc[i[g.loc[i]>0]].drop_duplicates().str[:2].value_counts().head(8).to_dict())
    for lab,bad in (('no Texas',['48']),('no TX/OK/IA/IL',['48','40','19','17'])): j=i[~i.str[:2].isin(bad)]; show(es_cell(W.loc[j],g,cty,range(2000,2017),(-5,-4,-3,-2),(0,1,2,3,4),outer=st,minc=5,top=T),f'Wind >={mw}MW {R}km local revenue, {lab}',(3,5,7))
    j=i[g.loc[i]>0]; show(es_cell(W.loc[j],g,cty,range(2000,2013),(-5,-4,-3,-2),(0,1,2,3,4),outer=st,nyt=True,minc=5,top=T),f'Wind >={mw}MW {R}km local revenue, later-treated controls',(3,5,7))
