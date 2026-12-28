"""Auri's nine lines that check the player's race: also accept the UBE body races. Override only, records copied verbatim
from 018Auri.esp, one set of GetIsRace conditions (OR) widened. Output -> staging, never into mods\\."""
import struct,zlib,os
from cmp_esp import walk
SRC=r"C:\1. AUTHORIA\mods"; OUT=r"C:\1. AUTHORIA\_tools\follower-banter\stage-20261220-auri\Authoria - Auri UBE Races.esp"
import glob
src=[p for p in glob.glob(SRC+r"\*\018Auri.esp")]; print(src); d=open(src[0],'rb').read()
MAP={0x013741:(0x5734,0x5735),0x013744:(0x5A179,0x5A17A),0x013746:(0x5A184,0x5A185),0x013748:(0x5A18E,0x5A18F),0x013749:(0x5A1AC,0x5A1AD),0x013747:(0x5A1B0,0x5A1B1)}
IDS=[0x4EFAB9,0x6011ED,0x0CC7C1,0x0CC7C2,0x6011EB,0x615614,0x6011EC,0x6062F1,0x61560F]
def parse(r):
    p=0
    while p<len(r):
        n=struct.unpack_from('<H',r,p+4)[0]; yield r[p:p+4],r[p+6:p+6+n]; p+=6+n
def sub(s,v): return s+struct.pack('<H',len(v))+v
recs={};walk(d,0,len(d),recs)
hn=struct.unpack_from('<I',d,4)[0]; mast=[v[:-1].decode('cp1252') for s,v in parse(d[24:24+hn]) if s==b'MAST']; own=len(mast); print('masters',mast)
assert mast[0].lower()=='skyrim.esm'
used=set()
NEED=set();topics={}
def fix(v): return v      # same master list as 018Auri.esp (her own index stays 5), UBE_AllRace.esp added after it
for i in IDS:
    fid=own<<24|i; sig,par,r=recs[fid]; assert sig==b'INFO'
    flags=struct.unpack_from('<I',r,8)[0]; body=r[24:]
    if flags&0x40000: body=zlib.decompress(body[4:]); flags&=~0x40000
    out=b''; log=[]; S=list(parse(body)); n=0
    for s,v in S:
        if s==b'CTDA':
            op=v[0]; func=struct.unpack_from('<H',v,8)[0]; p1,p2,run,ref=struct.unpack_from('<IIII',v,12)
            b=bytearray(v)
            if func in(69,72,566,56,58,59,74): pass
            if p1>>24==own and func!=0: struct.pack_into('<I',b,12,fix(p1))
            if ref: struct.pack_into('<I',b,24,fix(ref))
            log.append((func,hex(p1),op,run,hex(ref)))
            if func==69 and p1 in MAP:
                # original becomes OR; UBE twins follow; the last keeps the original's own AND/OR bit
                o=bytearray(b);o[0]|=1;out+=sub(s,bytes(o)); t=MAP[p1]
                for k,u in enumerate(t):
                    c=bytearray(b);struct.pack_into('<I',c,12,(own+1)<<24|u)
                    if k==0 or op&1: c[0]|=1
                    out+=sub(s,bytes(c))
                n+=1; continue
            v=bytes(b)
        elif s in(b'PNAM',b'TCLT',b'ANAM',b'TPIC',b'SNAM',b'LNAM',b'ONAM',b'DNAM') and len(v)==4: v=struct.pack('<I',fix(struct.unpack('<I',v)[0]))
        elif s==b'TRDT':
            x=struct.unpack_from('<I',v,16)[0]; b=bytearray(v);struct.pack_into('<I',b,16,fix(x));v=bytes(b)
        elif s==b'VMAD':
            pass
        elif s in(b'ENAM',b'CNAM',b'NAM1',b'NAM2',b'NAM3',b'RNAM'): pass
        else: raise SystemExit(('subrecord',s,v))
        out+=sub(s,v)
    assert n==1,(hex(i),n,log); print('%06X'%i,recs[par][0],hex(par),[s.decode() for s,_ in S if s not in(b'CTDA',)],log)
    topics.setdefault(par,[]).append(b'INFO'+struct.pack('<III',len(out),flags,fid)+struct.pack('<HHHH',0,0,44,0)+out)
def grup(l,t,c): return b'GRUP'+struct.pack('<I',24+len(c))+l+struct.pack('<iHHI',t,0,0,0)+c
body=b''
for par,infos in topics.items():
    sig,_,r=recs[par]; flags=struct.unpack_from('<I',r,8)[0]; assert not flags&0x40000; o=b''
    for s,v in parse(r[24:]):
        if s in(b'BNAM',b'QNAM'): v=struct.pack('<I',fix(struct.unpack('<I',v)[0]))
        elif s==b'TIFC': v=struct.pack('<I',len(infos))
        else: assert s in(b'EDID',b'FULL',b'PNAM',b'DATA',b'SNAM'),s
        o+=sub(s,v)
    nf=fix(par); body+=b'DIAL'+struct.pack('<III',len(o),flags,nf)+struct.pack('<HHHH',0,0,44,0)+o+grup(struct.pack('<I',nf),7,b''.join(infos))
hdr=sub(b'HEDR',struct.pack('<fII',1.7,len(IDS)+2*len(topics)+1,0x800))+sub(b'CNAM',b'Authoria\0')+sub(b'SNAM',b"Auri's race lines also accept UBE races.\0")
for m in mast+["018Auri.esp","UBE_AllRace.esp"]: hdr+=sub(b'MAST',m.encode()+b'\0')+sub(b'DATA',bytes(8))
open(OUT,'wb').write(b'TES4'+struct.pack('<III',len(hdr),0x200,0)+struct.pack('<HHHH',0,0,44,0)+hdr+grup(b'DIAL',0,body)); print('wrote',OUT,os.path.getsize(OUT))
