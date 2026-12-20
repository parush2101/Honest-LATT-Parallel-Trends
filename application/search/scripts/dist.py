import json,subprocess,concurrent.futures as cf,pandas as pd
def pull(base,keep,y):
    u=f'https://educationdata.urban.org/api/v1/{base.format(y=y)}'; R=[]
    while u:
        for k in range(4):
            try: d=json.loads(subprocess.run(['curl','-s','-m','120',u],capture_output=True,text=True).stdout); break
            except Exception: d=None
        if not d or 'results' not in d: print('fail',y,u); break
        R+=[{k:r.get(k) for k in keep} for r in d['results']]; u=d['next']
    return R
D={'enr':('school-districts/ccd/enrollment/{y}/grade-99/',('year','leaid','fips','enrollment'),range(1990,2023)),
   'fin':('school-districts/ccd/finance/{y}/',('year','leaid','fips','enrollment_fall_responsible','rev_total','rev_local_total','rev_local_prop_tax','exp_total','exp_current_instruction_total','exp_current_elsec_total','debt_longterm_outstand_end_fy','salaries_instruction','payments_charter_schools'),range(1994,2021))}
for n,(b,k,Y) in D.items():
    with cf.ThreadPoolExecutor(3) as ex: d=pd.DataFrame([r for q in ex.map(lambda y:pull(b,k,y),Y) for r in q])
    d.to_csv(f'edu/{n}.csv',index=False); print(n,d.shape,d.groupby('year').size().to_dict(),flush=True)
