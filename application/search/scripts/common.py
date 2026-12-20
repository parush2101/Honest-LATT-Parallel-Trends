import sys; sys.path.insert(0,'/Users/parusharora/Desktop/Claude_Test/honest-latt-sim/application/search'); from quick import *
R5='/Users/parusharora/Desktop/Claude_Test/did_frame/round5/d/'; R6='/Users/parusharora/Desktop/Claude_Test/did_frame/round6/'
def log100(x): x=x.astype(float); return 100*np.log(x.where(x>0))
