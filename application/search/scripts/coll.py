import json,subprocess,concurrent.futures as cf,pandas as pd
def pull(u):
    R=[]; u='https://educationdata.urban.org/api/v1/college-university/ipeds/'+u
    while u:
        for k in range(4):
            try: d=json.loads(subprocess.run(['curl','-s','-g','-m','120',u],capture_output=True,text=True).stdout); break
            except Exception: d=None
        if not d or 'results' not in d: print('fail',u,flush=True); break
        R+=d['results']; u=d['next']
    return R
Y=[1980]+list(range(1984,2023)); ex=cf.ThreadPoolExecutor(4)
K=('year','unitid','inst_name','state_abbr','sector','inst_control','institution_level','offering_highest_level','date_closed','inst_status')
d=pd.DataFrame([{k:r.get(k) for k in K} for q in ex.map(lambda y:pull(f'directory/{y}/'),Y) for r in q]); d.to_csv('edu/dir.csv',index=False); print(d.shape,d.groupby('year').size().to_dict(),flush=True)
for L in ('undergraduate','graduate'):
    d=pd.DataFrame([{k:r.get(k) for k in ('year','unitid','ftpt','class_level','degree_seeking','enrollment_fall')} for q in ex.map(lambda y:pull(f'fall-enrollment/{y}/{L}/race/sex/?race=99&sex=99&ftpt=99&class_level=99&degree_seeking=99'),range(1986,2023)) for r in q]); d.to_csv(f'edu/ef_{L}.csv',index=False); print(L,d.shape,d.groupby('year').size().to_dict(),flush=True)
