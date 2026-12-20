exec(open('/Users/parusharora/Desktop/Claude_Test/did_frame/round6/s/d18_stress_w.py').read().split("if __name__")[0]); from pr import *
for mw,R in ((20,10),(50,10),(1,10),(1,5),(20,15)):
    g=dist(*[t[t.mw>=mw][c] for c in ('ylat','xlong','p_year')],R,2*R)
    for k in OUT[:2]:
        W=Y[k]; i=W.index.intersection(g.index[g!=-1]).intersection(cty.index); pr(f'Wind>={mw} {R}km {k}',placebo(W.loc[i],g.loc[i],cty.loc[i],st.loc[i],range(2000,2017),(-5,-4,-3,-2),(0,1,2,3,4),top=T,minc=8,draws=200,cgrid=(3,5,7)))
