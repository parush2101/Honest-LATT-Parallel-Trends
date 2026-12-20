from ip import *
R=[]
for y in range(2001,2024):
    try: ic=rd(f'IC{y}')
    except Exception as e: print(y,'IC',e); continue
    a=ic
    if y>=2014:
        try: a=ic.merge(rd(f'ADM{y}'),on='unitid',how='left',suffixes=('','_a'))
        except Exception as e: print(y,'ADM',e)
    n=lambda c:pd.to_numeric(a[c],errors='coerce') if c in a else pd.Series(np.nan,a.index)
    o=pd.DataFrame(dict(unitid=a.unitid,y=y,test=n('admcon7'),foot=n('sport1'),dist=n('distnced') if 'distnced' in a else n('slo4') ,app=n('applcn').fillna(n('applcnm').fillna(0)+n('applcnw').fillna(0)),adm=n('admssn').fillna(n('admssnm').fillna(0)+n('admssnw').fillna(0)),enr=n('enrlt').fillna(n('enrlm').fillna(0)+n('enrlw').fillna(0)) if 'enrlm' in a or 'enrlt' in a else np.nan,appm=n('applcnm'),appw=n('applcnw')))
    try:
        h=rd(f'HD{y}'); o=o.merge(h[[c for c in ('unitid','instnm','stabbr','control','iclevel','hloffer','sector','opeflag') if c in h]],on='unitid',how='left')
    except Exception as e: print(y,'HD',e)
    try:
        e=rd(f'EFFY{y}'); 
        if 'effylev' in e and 'efytotlt' in e: e=e[e.effylev==1]; e=e.assign(tot=e.efytotlt)
        else:
            q=[c for c in e if c.startswith('fyrace')]; L=[c for c in e if 'lev' in c or 'lstudy' in c]; e=e[(e.effylev==1)] if 'effylev' in e else e[e.lstudy==999]; e=e.assign(tot=e.fyrace24 if 'fyrace24' in e else e.fyrace15.fillna(0)+e.fyrace16.fillna(0))
        o=o.merge(e[['unitid','tot']].drop_duplicates('unitid'),on='unitid',how='left')
    except Exception as x: print(y,'EFFY',repr(x)[:90])
    R.append(o)
d=pd.concat(R); d.to_pickle(R6+'ipeds/panel.pkl'); print(d.groupby('y').agg(n=('unitid','size'),app=('app',lambda x:(x>0).sum()),tot=('tot','count'),req=('test',lambda x:(x==1).sum()),opt=('test',lambda x:x.isin([2,3,5]).sum()),foot=('foot',lambda x:(x==1).sum()),dist=('dist',lambda x:(x==1).sum()),nm=('instnm','count')).T.to_string())
