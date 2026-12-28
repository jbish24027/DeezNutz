import os, struct, json, csv, sys
root=r"C:\1. AUTHORIA"; here=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(here,"stage","Authoria - Fix - Expression Strength Global")
EMO=1.15; MOD=1.10   # lowered 2026-12-19 (was 1.3 / 1.2)
LP=chr(92)*2+chr(63)+chr(92)
union=json.load(open(os.path.join(here,"union.json")))
rows=[]; nfiles=0; nmorph=0; skipped_eye=0
def factor(name, is_ube):
    if name.startswith(("Dialogue","Mood")): return EMO
    if name.startswith("Combat"): return 1.0 if is_ube else EMO   # NCE intent frozen on UBE
    if name.startswith(("Brow","Squint","Look")): return MOD
    return 1.0   # phonemes, blink, anything else
for k,v in sorted(union.items()):
    src=LP+os.path.join(root,"mods",v["mod"],v["rel"]); rel=v["rel"]
    base=os.path.basename(rel).lower()
    if "lash" not in base and ("eye" in base or "lens" in base):
        skipped_eye+=1; continue           # eyeball meshes: Look morphs move the eye itself
    is_ube="!ube" in rel.lower()
    d=bytearray(open(src,"rb").read())
    h=struct.unpack_from("<14I",d,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    off=64+12*V+24*T+8*U; changed=0; touched=[]
    for i in range(nM):
        nl=struct.unpack_from("<I",d,off)[0]; off+=4
        name=d[off:off+nl-1].decode("latin1"); off+=nl
        mult=struct.unpack_from("<f",d,off)[0]
        f=factor(name,is_ube)
        if f!=1.0 and mult!=0.0:
            struct.pack_into("<f",d,off,mult*f); changed+=1
            touched.append((name,f))
        off+=4+6*V
    if off!=len(d): print("SIZE MISMATCH",src,off,len(d)); sys.exit(1)
    if changed==0: continue
    dst=LP+os.path.join(OUT,rel); os.makedirs(os.path.dirname(dst),exist_ok=True)
    open(dst,"wb").write(d)
    nfiles+=1; nmorph+=changed
    rows.append((rel,v["mod"],V,changed))
with open(os.path.join(OUT,"_boost_manifest.csv"),"w",newline="",encoding="utf-8") as fh:
    w=csv.writer(fh); w.writerow(["file","source mod","verts","morphs scaled"]); w.writerows(rows)
print("files written",nfiles,"morphs scaled",nmorph,"eye meshes skipped",skipped_eye)
