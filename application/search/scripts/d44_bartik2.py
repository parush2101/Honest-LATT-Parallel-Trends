from bk2 import *
for k in ('population','authors population','QCEW employment'):
    run(k,'main',pl=500,cs=(1,2,3))
    run(k,'7 leads',pre=(-7,-6,-5,-4,-3,-2),cs=(2,3,5)); run(k,'3 leads',pre=(-4,-3,-2),cs=(1,2,3)); run(k,'post 1-4',post=(1,2,3,4),cs=(1,2,3))
    run(k,'state clusters',top=lambda f:f[:2],cs=(1,2,3)); run(k,'no Texas',keep=lambda f:f[:2]!='48',cs=(1,2,3)); 
    st=pd.Series(g.index.str[:2],g.index); run(k,'play x state controls',out=play+'_'+st,cs=(1,2,3))
