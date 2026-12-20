import io,contextlib
src=open('/Users/parusharora/Desktop/Claude_Test/did_frame/round6/s/d16_fin.py').read().split("EV=[")[0]; exec(src)
f['p']=f.rev_local_prop_tax.where(f.rev_local_prop_tax>0)/en; Y['property tax per pupil']=f.assign(z=100*np.log(f.p.astype(float))).pivot(index='leaid',columns='year',values='z'); Y['enrollment']=f.assign(z=100*np.log(en.astype(float))).pivot(index='leaid',columns='year',values='z')
T=lambda x:x[:2]; OUT=['local revenue per pupil','property tax per pupil','total revenue per pupil','enrollment']
if __name__=='__main__':
  for mw in (1,20,50,100):
    for R in (5,10,15,20):
        g=dist(*[t[t.mw>=mw][c] for c in ('ylat','xlong','p_year')],R,2*R); 
        for k in OUT[:2]:
            W=Y[k]; i=W.index.intersection(g.index[g!=-1]).intersection(cty.index); screen(es_cell(W.loc[i],g,cty,range(2000,2017),(-5,-4,-3,-2),(0,1,2,3,4),outer=st,minc=8,top=T),(3,5,7,10),f'Wind>={mw}MW {R}km {k}')
