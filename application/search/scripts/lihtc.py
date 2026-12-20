import json,subprocess,concurrent.futures as cf,pandas as pd
B='https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/LIHTC/FeatureServer/0/query?where=1=1&returnGeometry=true&outSR=4326&f=json&resultRecordCount=1000&orderByFields=OBJECTID&outFields=*&resultOffset='
def g(o):
    for k in range(4):
        try: return [dict(f['attributes'],x=(f.get('geometry') or {}).get('x'),y=(f.get('geometry') or {}).get('y')) for f in json.loads(subprocess.run(['curl','-s','-g','-m','60',B+str(o)],capture_output=True,text=True).stdout)['features']]
        except Exception as e: er=e
    print('fail',o,er); return []
with cf.ThreadPoolExecutor(6) as ex: d=pd.DataFrame([r for q in ex.map(g,range(0,51000,1000)) for r in q])
print(d.shape,d.columns.tolist()); d.to_pickle('hud/lihtc.pkl'); print(d.iloc[0].to_dict())
