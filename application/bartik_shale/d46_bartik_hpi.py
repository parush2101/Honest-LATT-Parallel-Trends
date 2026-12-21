from bk2 import *
from geo import W0
# county outcome = mean of tract HPI (100 x log); es_cell averages tracts inside each county cell
W=W0.copy(); W.columns=W.columns.astype(int); cty=pd.Series(W.index.str[:5],W.index)
gt=g.reindex(cty.values).set_axis(W.index); keep=gt.notna(); W=W[keep]; gt=gt[keep].astype(int); cty=cty[keep]; pt=play.reindex(cty.values).set_axis(W.index)
print('tracts',len(W),'treated counties with tracts',cty[gt>0].nunique(),'control counties',cty[gt==0].nunique(), 'years',W.columns.min(),W.columns.max())
lab='Bartik within play: tract HPI in county cells'
for nm,pre,post in (('main',PRE,POST),('3 leads',(-4,-3,-2),POST)):
    r=es_cell(W,gt,cty,G0,pre,post,outer=pt,minc=4,top=None)
    if r is None: print('none'); continue
    show(r,f'{lab} {nm}',(1,2,3,5))
    if nm=='main': pr('   placebo',placebo(W,gt,cty,pt,G0,pre,post,minc=4,draws=300,cgrid=(1,2,3,5)))
r=es_cell(W,gt,cty,G0,PRE,POST,outer=pt,minc=4,top=lambda f:f[:2]); show(r,f'{lab} state clusters',(1,2,3,5))
st=pd.Series(cty.str[:2].values,W.index); r=es_cell(W,gt,cty,G0,PRE,POST,outer=pt+'_'+st,minc=4); show(r,f'{lab} play x state controls',(1,2,3,5))
