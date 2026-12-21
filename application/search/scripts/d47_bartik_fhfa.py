from bk2 import *
import openpyxl
rows=[(r[2],int(r[3]),float(r[5])) for i,r in enumerate(openpyxl.load_workbook(R6+'../../honest-latt-sim/application/housing/fhfa_county.xlsx',read_only=True).active.iter_rows(values_only=True)) if i>6 and isinstance(r[2],str) and len(r[2])==5 and r[5] not in ('.',None)]
h=pd.DataFrame(rows,columns=['f','y','v']); O['county HPI']=log100(h.pivot_table(index='f',columns='y',values='v'))
i=g.index.intersection(O['county HPI'].dropna(subset=list(range(2000,2015))).index); print('treated with full HPI 2000-14',(g[i]>0).sum(),'controls',(g[i]==0).sum())
run('county HPI','main',pl=500,cs=(1,2,3,5)); run('county HPI','3 leads',pre=(-4,-3,-2),cs=(1,2,3,5)); run('county HPI','state clusters',top=lambda f:f[:2],cs=(1,2,3,5))
st=pd.Series(g.index.str[:2],g.index); run('county HPI','play x state controls',out=play+'_'+st,cs=(1,2,3,5)); run('county HPI','no Texas',keep=lambda f:f[:2]!='48',cs=(1,2,3,5))
