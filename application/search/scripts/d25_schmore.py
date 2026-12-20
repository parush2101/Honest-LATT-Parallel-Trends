from sch import *
W=log100(E.pivot_table(index='ncessch',columns='year',values='enrollment',aggfunc='first').loc[:,1995:2023].astype(float)); W=W[[chm[i]!=1 for i in W.index]]; st=pd.Series(W.index.str[:2],W.index); lea=pd.Series(W.index.str[:7],W.index); T=lambda x:x[:2]
tf=log100(d[d.teachers_fte>0].pivot_table(index='ncessch',columns='year',values='teachers_fte',aggfunc='first').loc[:,1995:2023].astype(float)).reindex(W.index); ptr=W-tf
for col,nm,y0 in (('title_i_schoolwide','Becomes schoolwide Title I',1999),('magnet','Becomes magnet school',1999)):
    S=d[d[col].isin([0,1])].pivot_table(index='ncessch',columns='year',values=col,aggfunc='first').loc[:,y0:2021].reindex(W.index); A=S.ffill(axis=1); n=S.notna().sum(axis=1); m=A.max(axis=1); t=A.eq(1).idxmax(axis=1); f=A.bfill(axis=1).iloc[:,0]; post=pd.Series((A.eq(1)).sum(axis=1)/(A.columns.max()-t+1),A.index)
    g=pd.Series(-1,W.index); g[(m==0)&(n>=12)]=0; g[(f==0)&(m==1)&(n>=12)&(post>=.95)]=t; print(nm,g[g>0].value_counts().sort_index().to_dict(),(g==0).sum())
    for k,Y in (('enrollment',W),('pupil-teacher ratio',ptr)): screen(es_cell(Y[(g!=-1).values],g,lea,range(2002,2018),(-4,-3,-2),(0,1,2,3,4),outer=st,minc=10,top=T),(1,2,3,5),f'{nm}, log {k}')
