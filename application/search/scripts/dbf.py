import struct,pandas as pd
def dbf(p):
    b=open(p,'rb').read(); n,h,r=struct.unpack('<IHH',b[4:12]); F=[]; o=32
    while b[o]!=13: F.append((b[o:o+11].split(b'\0')[0].decode(),b[o+16])); o+=32
    out={}; pos=1
    for nm,l in F: out[nm]=[b[h+i*r+pos:h+i*r+pos+l].decode('latin1').strip() for i in range(n)]; pos+=l
    return pd.DataFrame(out)
