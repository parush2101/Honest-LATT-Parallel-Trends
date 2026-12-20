from hc import *
from d35_air import pl,gas,op,re_,N
import geo
ctr=pd.read_pickle(R6+'hpi/L.pkl') if not hasattr(geo,'L0') else geo.L0
print(ctr.head(2))
