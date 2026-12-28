import os,struct,json,collections
root=r"C:\1. AUTHORIA"; here=os.path.dirname(os.path.abspath(__file__))
LP=chr(92)*2+chr(63)+chr(92)
OUT=os.path.join(here,"stage","Authoria - Fix - Expression Strength Global")
union=json.load(open(os.path.join(here,"union.json")))
bad=0; files=0; ratios=collections.Counter(); unexpected=0
for k,v in union.items():
    dst=os.path.join(OUT,v["rel"])
    if not os.path.exists(LP+dst): continue
    a=open(LP+os.path.join(root,"mods",v["mod"],v["rel"]),"rb").read(); b=open(LP+dst,"rb").read()
    files+=1
    if len(a)!=len(b): print("LEN",v["rel"]); bad+=1; continue
    h=struct.unpack_from("<14I",a,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    off=64+12*V+24*T+8*U; allowed=set()
    for i in range(nM):
        nl=struct.unpack_from("<I",a,off)[0]; off+=4; name=a[off:off+nl-1].decode("latin1"); off+=nl
        ma=struct.unpack_from("<f",a,off)[0]; mb=struct.unpack_from("<f",b,off)[0]
        if ma!=mb:
            allowed.update(range(off,off+4))
            r=round(mb/ma,3); ratios[(name,r)]+=1
            exp=1.15 if name.startswith(("Dialogue","Mood","Combat")) else 1.10 if name.startswith(("Brow","Squint","Look")) else None
            if exp is None or abs(r-exp)>0.002: unexpected+=1; print("UNEXPECTED",v["rel"],name,r)
        off+=4+6*V
    diff=[i for i in range(len(a)) if a[i]!=b[i]]
    if any(i not in allowed for i in diff): print("STRAY BYTES",v["rel"]); bad+=1
print("files checked",files,"bad",bad,"unexpected ratios",unexpected)
names=collections.Counter()
for (n,r),c in ratios.items(): names[n]+=c
print("morphs scaled by name:"); 
for n,c in sorted(names.items()): print(f"  {n:20s}{c}")
