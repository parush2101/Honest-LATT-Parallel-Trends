from bea import *
from pr import pr
from quick import placebo
T=lambda a:a[:2]; ix=B['income per head'].index; cell=pd.Series(ix,ix); st=pd.Series(ix.str[:2],ix)
import zipfile
def go(nm,g,G,mc=10,outs=None):
    g=g.reindex(ix).fillna(0).astype(int); print('##',nm,'treated',(g>0).sum(),'never',(g==0).sum(),flush=True)
    for k in outs or B:
        i=g.index[g!=-1]
        try: pr(f'{nm}: {k}',placebo(B[k].loc[i],g[i],cell[i],st[i],G,(-5,-4,-3,-2),(0,1,2,3,4),top=T,draws=150,minc=mc,cgrid=(1,2,3)))
        except Exception as e: print(nm,k,repr(e)[:90])
# hospitals
z=zipfile.ZipFile(R6+'pos/o19.zip'); n=z.namelist()[0]; h=pd.read_csv(z.open(n),dtype=str,encoding='latin1',usecols=lambda c:c.upper() in ('PRVDR_CTGRY_CD','PRVDR_CTGRY_SBTYP_CD','FIPS_STATE_CD','FIPS_CNTY_CD','TRMNTN_EXPRTN_DT','PGM_TRMNTN_CD','ORGNL_PRTCPTN_DT','BED_CNT','CRTFD_BED_CNT'))
h.columns=h.columns.str.upper(); h=h[(h.PRVDR_CTGRY_CD=='01')]; print(h.PRVDR_CTGRY_SBTYP_CD.value_counts().to_dict()); h['f']=h.FIPS_STATE_CD.str.zfill(2)+h.FIPS_CNTY_CD.str.zfill(3); h['ty']=pd.to_numeric(h.TRMNTN_EXPRTN_DT.str[:4]); h['oy']=pd.to_numeric(h.ORGNL_PRTCPTN_DT.str[:4])
a=h[h.PRVDR_CTGRY_SBTYP_CD.isin(['01','1'])]; c=h[h.PRVDR_CTGRY_SBTYP_CD=='11']
cl=a[(a.PGM_TRMNTN_CD.str.zfill(2)=='01')&(a.ty>=1990)].groupby('f').ty.min(); cah=c.groupby('f').oy.min(); cl2=cl.copy(); cl2[(cah.reindex(cl.index)-cl).abs()<=2]=-1
go('First hospital closure (voluntary merger/closure code)',cl2,range(1991,2017)); go('First critical-access conversion',cah,range(1998,2012))
# power plants
import re
fp=pd.read_csv(R6+'coal/fips.csv',dtype=str) if os.path.exists(R6+'coal/fips.csv') else None
