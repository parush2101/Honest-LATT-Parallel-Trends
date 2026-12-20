from bea import *
from d19_leads import show
from pr import pr
from quick import placebo
import zipfile
T=lambda a:a[:2]; ix=B['income per head'].index; cell=pd.Series(ix,ix); st=pd.Series(ix.str[:2],ix)
z=zipfile.ZipFile(R6+'pos/o19.zip'); h=pd.read_csv(z.open(z.namelist()[0]),dtype=str,encoding='latin1',usecols=lambda c:c.upper() in ('PRVDR_NUM','FAC_NAME','PRVDR_CTGRY_CD','PRVDR_CTGRY_SBTYP_CD','FIPS_STATE_CD','FIPS_CNTY_CD','TRMNTN_EXPRTN_DT','PGM_TRMNTN_CD','ORGNL_PRTCPTN_DT','BED_CNT','CRTFD_BED_CNT'))
h.columns=h.columns.str.upper(); h=h[h.PRVDR_CTGRY_CD=='01']; h['f']=h.FIPS_STATE_CD.str.zfill(2)+h.FIPS_CNTY_CD.str.zfill(3); h['ty']=pd.to_numeric(h.TRMNTN_EXPRTN_DT.str[:4]); h['oy']=pd.to_numeric(h.ORGNL_PRTCPTN_DT.str[:4]); h['beds']=pd.to_numeric(h.BED_CNT,errors='coerce'); h['code']=h.PGM_TRMNTN_CD.str.zfill(2)
gen=h[h.PRVDR_CTGRY_SBTYP_CD.isin(['01','11'])]; cah=h[h.PRVDR_CTGRY_SBTYP_CD=='11'].groupby('f').oy.min()
pp=tab(20)
def active(y): return gen[(gen.oy<=y)&((gen.ty>y)|gen.ty.isna())].groupby('f').size()
N=pd.DataFrame({y:active(y) for y in range(1985,2020)}).reindex(ix).fillna(0)
def closures(kind='any'):
    """any: first terminated short-term hospital coded merger/closure, not within 2 years of a critical-access conversion
    net: first year the number of general hospitals falls and stays at or below that level for 5 years; last: county loses its last hospital"""
    if kind=='any':
        a=h[h.PRVDR_CTGRY_SBTYP_CD.isin(['01'])&(h.code=='01')&(h.ty>=1990)]; g=a.groupby('f').ty.min(); g[(cah.reindex(g.index)-g).abs()<=2]=-1; return g.reindex(ix).fillna(0).astype(int)
    g=pd.Series(0,ix)
    for f,v in zip(ix,N.values):
        d=np.diff(v); 
        for j in range(5,len(d)):
            if d[j]<0 and v[j+1:j+6].max()<=v[j+1] and (kind=='net' or v[j+1]==0): g[f]=N.columns[j+1]; break
    if kind=='last': fn=closures('net'); g[(g==0)&(fn>0)]=-1; g[(g==0)&(N.max(axis=1)==0)]=-1
    return g
def run(g,k,lab,keep=None,G=range(1991,2016),cs=(1,1.5,2,3),minc=10,nyt=False,pl=150,outer=st,top=T,PRE=(-5,-4,-3,-2),POST=(0,1,2,3,4)):
    i=g.index[(g!=-1)&((g>0) if nyt else True)]; i=i if keep is None else i[keep.reindex(i).values]; a=dict(PRE=PRE,POST=POST); r=es_cell(B[k].loc[i],g[i],cell[i],G,outer=outer[i],minc=minc,top=top,nyt=nyt,**a)
    if r is None: print(lab,'none'); return
    show(r,f'{lab}: {k}',cs)
    if pl: pr(f'{lab}: {k}',placebo(B[k].loc[i],g[i],cell[i],outer[i],G,top=top,minc=minc,draws=pl,cgrid=cs,**a))
    return r
