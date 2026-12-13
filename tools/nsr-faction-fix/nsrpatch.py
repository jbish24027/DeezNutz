import pefile,struct,sys,hashlib,os
src=r'C:\1. AUTHORIA\mods\NPC Situational Reactions AE\SKSE\Plugins\NSR.dll'
out=sys.argv[1]
d=bytearray(open(src,'rb').read())
pe=pefile.PE(data=bytes(d),fast_load=True)
def off(rva): return pe.get_offset_from_rva(rva)
CALL=0x1005E1; TGT=0x15F2A0
o=off(CALL); assert d[o]==0xE8 and struct.unpack_from('<i',d,o+1)[0]==TGT-(CALL+5)
# find an 18+ byte int3 run inside .text
text=[s for s in pe.sections if s.Name.startswith(b'.text')][0]
ts=text.PointerToRawData; te=ts+min(text.SizeOfRawData,text.Misc_VirtualSize)
need=18; run=0; cave=None
for i in range(ts,te):
    run = run+1 if d[i]==0xCC else 0
    if run>=need+2: cave=i-run+2; break      # leave 1 byte of padding before
assert cave, 'no cave'
crva=pe.get_rva_from_offset(cave)
code=bytes.fromhex('488B4120'+'483B4130'+'7405')            # mov rax,[rcx+20]; cmp rax,[rcx+30]; je +5
jmp=crva+10; code+=b'\xE9'+struct.pack('<i',TGT-(jmp+5))     # jmp GetName
code+=bytes.fromhex('31C0C3')                                # xor eax,eax; ret
assert len(code)==18 and all(b==0xCC for b in d[cave:cave+18])
d[cave:cave+18]=code
struct.pack_into('<i',d,o+1,crva-(CALL+5))
os.makedirs(os.path.dirname(out),exist_ok=True)
open(out,'wb').write(d)
print('cave rva %06X'%crva,'orig md5',hashlib.md5(open(src,'rb').read()).hexdigest(),'new md5',hashlib.md5(d).hexdigest(),len(d))
