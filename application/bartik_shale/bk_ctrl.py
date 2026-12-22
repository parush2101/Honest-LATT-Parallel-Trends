"""How much does sampling noise in the comparison-county means add to the standard errors? es_cell uses treated-county influence only."""
from bk2 import *
import openpyxl
rows=[(r[2],int(r[3]),float(r[5])) for i,r in enumerate(openpyxl.load_workbook(R6+'../../honest-latt-sim/application/housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)) if i>6 and isinstance(r[2],str) and len(r[2])==5 and r[5] not in ('.',None)]
h=pd.DataFrame(rows,columns=['f','y','v']); O['county HPI']=log100(h.pivot_table(index='f',columns='y',values='v'))
def full(k,out=play,drop=()):
    """es_cell result with comparison-county influence rows appended to U"""
    i=g.index[g!=-1].intersection(O[k].index); W=O[k].loc[i]; r=es_cell(W,g[i],cell[i],G0,PRE,POST,outer=out[i],minc=4); ev=list(PRE)+list(POST)
    ids=[f for f in i if g[f]==0]; pos={f:q for q,f in enumerate(ids)}; C=np.zeros((len(ids),len(r['G']),len(ev)))
    for j,y in enumerate(r['G']):
        X=pd.DataFrame(W[[y+e for e in ev]].values-W[[y-1]].values,index=i).astype(float).dropna(); T=X.index[(g[X.index]==y)]; N=X.index[g[X.index]==0]; o=out[N]; n=o.value_counts(); T=[f for f in T if n.get(out[f],0)>=3]
        assert len(T)==r['nn'][j]
        for q,m in out[T].value_counts().items():
            Z=X.loc[N[(o==q).values]]; C[[pos[f] for f in Z.index],j]-=(m/len(T))*(Z-Z.mean()).values/np.sqrt(len(Z)*(len(Z)-1))
    q=dict(r); q['U']=np.concatenate([r['U'],C]); return r,q
if __name__=='__main__':
    ps=play+'_'+pd.Series(play.index.str[:2],play.index)
    for k,out,lab,dr in (('population',play,'main',()),('population',play,'no 2010',(2010,)),('population',play,'no 2007',(2007,)),('population',ps,'play x state',()),('authors population',play,'alt series',()),('county HPI',play,'HPI',())):
        a,b=full(k,out)
        for t,r in (('old',a),('new',b)):
            x=hybrid(r,3.,drop=dr); print(lab,t,'ATT %.2f (%.2f) LATT %.2f (%.2f) gap %.2f (%.2f) adj [%.2f,%.2f]'%tuple(x[z] for z in ('ATT','sA','LATT','se','gap','sgap','lo','hi')))
