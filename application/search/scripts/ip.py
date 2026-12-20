from common import *
import zipfile,re
def rd(f,cols=None):
    z=zipfile.ZipFile(R6+f'ipeds/{f}.zip'); n=[x for x in z.namelist() if x.lower().endswith('.csv')]; n=[x for x in n if '_rv' in x.lower()] or n; d=pd.read_csv(z.open(n[0]),encoding='latin1',low_memory=False); d.columns=d.columns.str.strip().str.lower().str.replace('ï»¿',''); return d
