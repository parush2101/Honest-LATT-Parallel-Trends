import json,subprocess,concurrent.futures as cf,pandas as pd
def g(y):
    u=f'https://educationdata.urban.org/api/v1/schools/ccd/directory/{y}/?charter=1'; R=[]
    while u:
        for k in range(4):
            try: d=json.loads(subprocess.run(['curl','-s','-m','90',u],capture_output=True,text=True).stdout); break
            except Exception: d=None
        if not d or 'results' not in d: print('fail',y,u); break
        R+=[{k:r.get(k) for k in ('year','ncessch','latitude','longitude','fips','leaid','county_code','enrollment','school_status','virtual')} for r in d['results']]; u=d['next']
    print(y,len(R),flush=True); return R
with cf.ThreadPoolExecutor(3) as ex: pd.DataFrame([r for q in ex.map(g,range(1998,2023)) for r in q]).to_csv('edu/charter.csv',index=False)
