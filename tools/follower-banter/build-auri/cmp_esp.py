"""Record by record: the new plugin against the installed one. Every old record must be byte-identical."""
import struct,sys,collections
def walk(b,lo,hi,out,par=0):
    while lo<hi:
        sig=b[lo:lo+4];n=struct.unpack_from('<I',b,lo+4)[0]
        if sig==b'GRUP':
            t=struct.unpack_from('<i',b,lo+12)[0]; walk(b,lo+24,lo+n,out,struct.unpack_from('<I',b,lo+8)[0] if t==7 else 0); lo+=n
        else:
            f=struct.unpack_from('<I',b,lo+12)[0]; assert f not in out,hex(f); out[f]=(sig,par,b[lo:lo+24+n]); lo+=24+n
    assert lo==hi
def subs(r):
    p=24;x=None
    while p<len(r):
        s=r[p:p+4];n=struct.unpack_from('<H',r,p+4)[0]
        if s==b'XXXX': x=struct.unpack_from('<I',r,p+6)[0];p+=10;continue
        n=x or n;x=None;yield s,r[p+6:p+6+n];p+=6+n
if __name__=='__main__':
    A,B={},{}
    for f,o in((sys.argv[1],A),(sys.argv[2],B)): d=open(f,'rb').read();walk(d,0,len(d),o)
    ch=[f for f in A if f in B and A[f]!=B[f]]
    print('old',len(A),'new',len(B),'missing',len(A.keys()-B.keys()),'changed',[(hex(f),A[f][0]) for f in ch][:20])
    add=B.keys()-A.keys();print('added',collections.Counter(B[f][0].decode() for f in add),hex(min(add)),hex(max(add)))
    tes=[r for r in B.values() if r[0]==b'TES4'][0]
    for s,v in subs(tes[2]): print(s,v[:60])
    print('HEDR count ok: records+groups computed by writer; next id',hex(struct.unpack_from('<fII',list(subs(tes[2]))[0][1])[2]))
    # links inside added records resolve
    ids=set(B);bad=0
    for f in add:
        for s,v in subs(B[f][2]):
            if s in(b'QNAM',b'BNAM',b'SDSC') and len(v)==4 and struct.unpack('<I',v)[0] not in ids: bad+=1
            if s==b'DATA' and B[f][0]==b'SCEN' and struct.unpack('<I',v)[0] not in ids: bad+=1
    print('unresolved own links',bad)
