import struct, numpy as np
def read_tri(p):
    b = open(p,'rb').read(); assert b[:4]==b'PIRT'; o=4
    ns, = struct.unpack_from('<H', b, o); o+=2; out=[]
    for _ in range(ns):
        L=b[o]; nm=b[o+1:o+1+L].decode('latin1'); o+=1+L
        nm_, = struct.unpack_from('<H', b, o); o+=2; morphs={}
        for _ in range(nm_):
            L=b[o]; mn=b[o+1:o+1+L].decode('latin1'); o+=1+L
            mult, cnt = struct.unpack_from('<fH', b, o); o+=6
            rec=np.frombuffer(b, np.dtype([('i','<u2'),('v','<i2',3)]), cnt, o); o+=8*cnt
            morphs[mn]=(mult, rec['i'].copy(), rec['v'].astype(float)*mult)
        out.append((nm,morphs))
    nuv, = struct.unpack_from('<H', b, o)
    return out, nuv, len(b)-o
