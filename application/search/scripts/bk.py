from common import *
from d19_leads import show
d=pd.read_csv(R6+'fdic/banks.csv',low_memory=False); d['y']=d.REPDTE//10000; P=lambda v:d.pivot(index='CERT',columns='y',values=v); st=d.groupby('CERT').STALP.first(); ASS=P('ASSET')
sz=pd.cut(d.sort_values('y').groupby('CERT').ASSET.first(),[0,2.5e4,5e4,1e5,2.5e5,1e12],labels=list('abcde')).astype(str); K=P('BKCLASS')
for v in ('EQ','ROAPTX','NETINC','ITAX'): d[v]=pd.to_numeric(d[v],errors='coerce')
O={'loans':log100(P('LNLSNET')),'assets':log100(ASS),'deposits':log100(P('DEP')),'employees':log100(P('NUMEMP'))}
G_=100*(ASS.astype(float)/ASS.astype(float).shift(1,axis=1)-1) # annual growth, used to flag mergers
def switch(A,B):
    "first move from class set A to class set B, absorbing; never = always in A"
    g=pd.Series(-1,K.index)
    for u,v in zip(K.index,K.values):
        ok=[i for i,x in enumerate(v) if isinstance(x,str)]
        if len(ok)<8: continue
        s=[v[i] for i in ok]
        if all(x in A for x in s): g[u]=0
        elif s[0] in A:
            t=next(i for i,x in enumerate(s) if x not in A)
            if all(x in B for x in s[t:]): g[u]=K.columns[ok[t]]
    return g
N2S=switch({'N'},{'NM','SM'}); S2N=switch({'NM','SM'},{'N'}); NM2SM=switch({'NM'},{'SM'}); T2C=switch({'SB','SI','SL','SA'},{'NM','SM','N'})
