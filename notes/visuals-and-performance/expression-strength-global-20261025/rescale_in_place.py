import os,struct,json,collections,subprocess,sys
out=subprocess.run(["tasklist"],capture_output=True,text=True).stdout.lower()
if "modorganizer.exe" in out or "skyrimse.exe" in out: print("MO2 or game running, abort"); sys.exit(1)
EMO=1.15; MOD=1.10
root=r"C:\1. AUTHORIA"; notes=r"D:\1. MOD STUFF\authoria-repo\notes\visuals-and-performance\expression-strength-global-20261025"
LP=chr(92)*2+chr(63)+chr(92)
G=os.path.join(root,"mods","Authoria - Fix - Expression Strength Global")
union=json.load(open(os.path.join(notes,"union.json")))
nf=0; nm=0; odd=0
for k,v in union.items():
    bp=LP+os.path.join(G,v["rel"])
    if not os.path.exists(bp): continue
    a=open(LP+os.path.join(root,"mods",v["mod"],v["rel"]),"rb").read(); b=bytearray(open(bp,"rb").read())
    if len(a)!=len(b): print("LEN",v["rel"]); odd+=1; continue
    h=struct.unpack_from("<14I",a,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    off=64+12*V+24*T+8*U; ch=0
    for i in range(nM):
        nl=struct.unpack_from("<I",a,off)[0]; off+=4; name=a[off:off+nl-1].decode("latin1"); off+=nl
        ma=struct.unpack_from("<f",a,off)[0]; mb=struct.unpack_from("<f",b,off)[0]
        if ma!=mb:   # only morphs the original build boosted
            r=mb/ma
            if abs(r-1.3)<0.002: f=EMO
            elif abs(r-1.2)<0.002: f=MOD
            else: print("ODD",v["rel"],name,r); odd+=1; f=None
            if f: struct.pack_into("<f",b,off,ma*f); ch+=1
        off+=4+6*V
    if off!=len(a): print("SIZE",v["rel"]); sys.exit(1)
    if ch: open(bp,"wb").write(b); nf+=1; nm+=ch
print("files rewritten",nf,"multipliers",nm,"odd",odd)
